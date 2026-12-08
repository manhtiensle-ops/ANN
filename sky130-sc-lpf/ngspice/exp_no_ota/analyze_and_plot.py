#!/usr/bin/env python3
"""
Analyze Ngspice Control Experiment (With vs. Without 5T-OTA across Cases A-E)
and render a 300-DPI IEEE comparison figure + JSON summary.

Outputs:
  - ngspice/exp_no_ota/exp_no_ota_metrics.json
  - slides/figs/exp_no_ota_comparison.png
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares
from scipy.signal.windows import hann

EXP_DIR = Path(__file__).resolve().parent
ROOT_DIR = EXP_DIR.parents[1]
FIG_PATH = ROOT_DIR / "slides" / "figs" / "exp_no_ota_comparison.png"
JSON_PATH = EXP_DIR / "exp_no_ota_metrics.json"

sys.path.insert(0, str(ROOT_DIR / ".agents" / "skills" / "ieee-slide-engine" / "resources"))
from ieee_plot_style import IEEE_COLORS as C, apply_ieee_style  # noqa: E402

F_CLK = 10.0e6
T_CLK = 1.0 / F_CLK
ALPHA_IDEAL = 1.0 / 9.0
VCM = 0.9
FC_GOLDEN = (F_CLK / (2.0 * math.pi)) * math.acos(143.0 / 144.0)  # 187674.61 Hz
TONE_BINS = [1, 2, 3, 4, 5, 6, 8, 12, 20, 40, 80]

CASE_META = [
    ("caseA", "Case A: +5T-OTA, CL=1 pF (Baseline)", "+5T-OTA | CL=1 pF", C["teal"], "-", "o"),
    ("caseB", "Case B: No OTA, CL=0 (Unloaded)", "No OTA | CL=0 (Open)", C["cobalt"], "--", "^"),
    ("caseC", "Case C: No OTA, CL=1 pF", "No OTA | CL=1 pF", C["amber"], "-", "s"),
    ("caseD", "Case D: No OTA, CL=5 pF (Pad/Probe)", "No OTA | CL=5 pF", C["crimson"], "-", "D"),
    ("caseE", "Case E: No OTA, CL=1 pF || RL=100 kΩ", "No OTA | CL=1pF||100kΩ", "#7C3AED", "-", "v"),
]


def sample_at_times(t_vec: np.ndarray, y_vec: np.ndarray, ts: np.ndarray) -> np.ndarray:
    _, uidx = np.unique(t_vec, return_index=True)
    return np.interp(ts, t_vec[uidx], y_vec[uidx])


def parse_spice_log(path: Path) -> dict[str, float]:
    vals: dict[str, float] = {}
    for ln in path.read_text().splitlines():
        m = re.match(r"^\s*([@\w.\[\]()+-]+)\s*=\s*([-+0-9.eE]+)", ln)
        if m:
            vals[m.group(1).strip().lower()] = float(m.group(2))
    return vals


def analyze_bode_case(case_id: str) -> dict:
    arr = np.loadtxt(EXP_DIR / f"tb_bode_{case_id}.txt")
    t, vin, vout = arr[:, 0], arr[:, 1], arr[:, 3]
    n_settle, n_fft = 256, 256
    idx = np.arange(n_settle, n_settle + n_fft, dtype=float)
    x = sample_at_times(t, vin, idx * T_CLK + 48.0e-9) - VCM
    y = sample_at_times(t, vout, idx * T_CLK + 98.0e-9) - VCM

    X = np.fft.rfft(x)
    Y = np.fft.rfft(y)
    freqs_all = np.fft.rfftfreq(n_fft, d=T_CLK)
    freqs = freqs_all[TONE_BINS]
    mag_db = 20.0 * np.log10(np.abs(Y[TONE_BINS] / X[TONE_BINS]))

    # Fit exact 1-pole discrete transfer function H(z) = G_DC*(1-a1)/(1-a1*z^-1)
    def resid(p: np.ndarray) -> np.ndarray:
        g_dc, a1 = p
        z_inv = np.exp(-1j * 2.0 * np.pi * freqs * T_CLK)
        h = (g_dc * (1.0 - a1)) / (1.0 - a1 * z_inv)
        return 20.0 * np.log10(np.abs(h)) - mag_db

    sol = least_squares(resid, [10.0 ** (mag_db[0] / 20.0), 0.9], bounds=([1e-3, 0.05], [2.0, 0.9999]))
    g_dc, a1 = float(sol.x[0]), float(sol.x[1])
    g_dc_db = 20.0 * math.log10(g_dc)
    alpha_eff = 1.0 - a1
    arg = 1.0 - (alpha_eff ** 2) / (2.0 * a1)
    fc_rel_hz = (F_CLK / (2.0 * math.pi)) * math.acos(arg) if -1.0 <= arg <= 1.0 else float("nan")
    fc_err_pct = 100.0 * (fc_rel_hz - FC_GOLDEN) / FC_GOLDEN

    # Gate check: fc within +-5% of Golden AND DC passband gain within +-1 dB of 0 dB
    pass_gate = (abs(fc_err_pct) < 5.0) and (abs(g_dc_db) < 1.0)

    return {
        "freqs_Hz": freqs.tolist(),
        "mag_dB": mag_db.tolist(),
        "G_DC_linear": g_dc,
        "G_DC_dB": g_dc_db,
        "a1_pole": a1,
        "alpha_eff": alpha_eff,
        "fc_Hz": fc_rel_hz,
        "fc_err_vs_golden_pct": fc_err_pct,
        "fit_max_err_dB": float(np.max(np.abs(sol.fun))),
        "gain_39k_dB": float(mag_db[0]),
        "gain_156k_dB": float(mag_db[3]),
        "gain_1p56M_dB": float(mag_db[9]),
        "gain_3p12M_dB": float(mag_db[10]),
        "pass_gate": pass_gate,
    }


def analyze_tran_58k(case_id: str) -> dict:
    lg = parse_spice_log(EXP_DIR / f"tb_tran58k_{case_id}.log")
    arr = np.loadtxt(EXP_DIR / f"tb_tran58k_{case_id}.txt")
    t, vin, vout = arr[:, 0], arr[:, 1], arr[:, 3]

    n_settle, n_fft, m_sig = 256, 512, 3
    idx = np.arange(n_settle, n_settle + n_fft, dtype=float)
    xs = sample_at_times(t, vin, idx * T_CLK + 48.0e-9)
    ys = sample_at_times(t, vout, idx * T_CLK + 98.0e-9)

    X = np.fft.rfft(xs - np.mean(xs))
    Y = np.fft.rfft(ys - np.mean(ys))
    v_fund_pk_mv = (2.0 * np.abs(Y[m_sig]) / n_fft) * 1e3
    gain_db = 20.0 * math.log10(np.abs(Y[m_sig]) / np.abs(X[m_sig]))

    # Hann-windowed SFDR/THD
    y_ac = ys - np.mean(ys)
    win = hann(n_fft, sym=False)
    cg = np.sum(win) / n_fft
    enbw = n_fft * np.sum(win ** 2) / (np.sum(win) ** 2)
    spec = np.fft.rfft(y_ac * win)
    psd = (np.abs(spec) / (n_fft * cg)) ** 2
    psd[1:-1] *= 2.0
    bp = psd / enbw
    sig_bins = {1, 2, 3, 4, 5}
    p_sig = float(sum(bp[b] for b in sig_bins))
    harm_bins: set[int] = set()
    for k in range(2, 8):
        b0 = (k * m_sig) % n_fft
        b0 = b0 if b0 <= n_fft // 2 else n_fft - b0
        harm_bins |= ({b for b in range(b0 - 2, b0 + 3) if 0 <= b <= n_fft // 2} - sig_bins - {0, 1, 2})
    p_harm = float(sum(bp[b] for b in harm_bins))
    spur_cands = [b for b in range(3, n_fft // 2 + 1) if b not in sig_bins]
    b_spur = max(spur_cands, key=lambda b: psd[b])
    p_spur = float(sum(bp[b] for b in range(max(3, b_spur - 1), min(n_fft // 2 + 1, b_spur + 2)) if b not in sig_bins))
    thd_db = 10.0 * math.log10(max(p_harm, 1e-32) / p_sig)
    sfdr_db = 10.0 * math.log10(p_sig / max(p_spur, 1e-32))

    # Extract exact 2-period steady-state window [42.667 us, 76.8 us] for clean plotting
    _, uidx = np.unique(t, return_index=True)
    t_u, vin_u, vout_u = t[uidx], vin[uidx], vout[uidx]

    return {
        "t_us": t_u * 1e6,
        "vin": vin_u,
        "vout": vout_u,
        "vout_pp_mV": lg["vout_pp"] * 1e3,
        "vout_dc_V": lg["vout_dc"],
        "v_fund_pk_mV": float(v_fund_pk_mv),
        "gain_58k_dB": float(gain_db),
        "SFDR_dB": float(sfdr_db),
        "THD_dB": float(thd_db),
    }


def analyze_tran_150k(case_id: str) -> dict:
    lg = parse_spice_log(EXP_DIR / f"tb_tran150k_{case_id}.log")
    arr = np.loadtxt(EXP_DIR / f"tb_tran150k_{case_id}.txt")
    t, vin, vout = arr[:, 0], arr[:, 1], arr[:, 3]

    # 40.0 us .. 60.0 us = 200 clocks = 3 exact cycles of 150 kHz
    idx = np.arange(400, 600, dtype=float)
    xs = sample_at_times(t, vin, idx * T_CLK + 48.0e-9)
    ys = sample_at_times(t, vout, idx * T_CLK + 98.0e-9)
    X = np.fft.rfft(xs - np.mean(xs))
    Y = np.fft.rfft(ys - np.mean(ys))
    v_fund_pk_mv = (2.0 * np.abs(Y[3]) / 200.0) * 1e3
    gain_db = 20.0 * math.log10(np.abs(Y[3]) / np.abs(X[3]))

    _, uidx = np.unique(t, return_index=True)
    return {
        "t_us": t[uidx] * 1e6,
        "vin": vin[uidx],
        "vout": vout[uidx],
        "vout_pp_mV": lg["vout_pp"] * 1e3,
        "vout_dc_V": lg["vout_dc"],
        "v_fund_pk_mV": float(v_fund_pk_mv),
        "gain_150k_dB": float(gain_db),
    }


def make_comparison_figure(bode_all: dict, t58_all: dict, t150_all: dict) -> None:
    apply_ieee_style()
    fig = plt.figure(figsize=(16.2, 8.5), dpi=300, facecolor="#FFFFFF")
    gs = fig.add_gridspec(2, 3, height_ratios=[2.35, 1.15], hspace=0.34, wspace=0.22)

    ax_bode = fig.add_subplot(gs[0, 0])
    ax_58k = fig.add_subplot(gs[0, 1])
    ax_150k = fig.add_subplot(gs[0, 2])
    ax_tbl = fig.add_subplot(gs[1, :])

    # ------------------------------------------------------------------
    # Panel 1: 11-Tone Multisine Bode Magnitude + Fitted 1-Pole Curves
    # ------------------------------------------------------------------
    f_grid = np.logspace(np.log10(15.0e3), np.log10(4.0e6), 600)
    z_inv = np.exp(-1j * 2.0 * np.pi * f_grid * T_CLK)

    # Ideal Golden reference curve
    h_gold = 20.0 * np.log10(np.abs(ALPHA_IDEAL / (1.0 - (1.0 - ALPHA_IDEAL) * np.exp(-1j * 2.0 * np.pi * f_grid * T_CLK))))
    ax_bode.semilogx(f_grid / 1e3, h_gold, ":", color="#64748B", lw=1.4, label=f"Golden H(z) ({FC_GOLDEN/1e3:.1f} kHz)")

    for cid, _, short_lbl, col, ls, mk in CASE_META:
        b = bode_all[cid]
        g_dc, a1 = b["G_DC_linear"], b["a1_pole"]
        h_fit = 20.0 * np.log10(np.abs((g_dc * (1.0 - a1)) / (1.0 - a1 * z_inv)))
        ax_bode.semilogx(f_grid / 1e3, h_fit, linestyle=ls, color=col, lw=1.9, alpha=0.92, label=short_lbl)
        ax_bode.semilogx(np.array(b["freqs_Hz"]) / 1e3, b["mag_dB"], mk, color=col, ms=4.3, zorder=4)

    ax_bode.axhline(-3.01, color="#334155", ls="--", lw=1.0, alpha=0.75)
    ax_bode.text(1450.0, -4.5, "-3.01 dB", fontsize=8.0, color="#334155", fontweight="bold")

    # Mark exact -3 dB crossings for A, B, C, D
    fc_a = bode_all["caseA"]["fc_Hz"] / 1e3
    fc_b = bode_all["caseB"]["fc_Hz"] / 1e3
    fc_c = bode_all["caseC"]["fc_Hz"] / 1e3
    fc_d = bode_all["caseD"]["fc_Hz"] / 1e3
    g_dc_e = bode_all["caseE"]["G_DC_dB"]

    for fc_val, col in ((fc_a, C["teal"]), (fc_b, C["cobalt"]), (fc_c, C["amber"]), (fc_d, C["crimson"])):
        ax_bode.plot(fc_val, -3.01, "*", color=col, ms=9.5, mec="#0F172A", mew=0.5, zorder=6)

    # Zero-overlap callouts placed strictly in empty quadrants
    ax_bode.annotate(
        f"D ($C_L$=5pF): {fc_d:.1f} kHz\n(-83.9% FAIL)",
        xy=(fc_d, -3.01),
        xytext=(16.2, 2.5),
        fontsize=7.6,
        fontweight="bold",
        color="#991B1B",
        bbox=dict(boxstyle="round,pad=0.22", fc="#FEF2F2", ec=C["crimson"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["crimson"], lw=1.0),
    )
    ax_bode.annotate(
        f"C ($C_L$=1pF): {fc_c:.1f} kHz\n(-49.5% FAIL)",
        xy=(fc_c, -3.01),
        xytext=(128.0, 2.5),
        fontsize=7.6,
        fontweight="bold",
        color="#92400E",
        bbox=dict(boxstyle="round,pad=0.22", fc="#FFFBEB", ec=C["amber"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.0),
    )
    ax_bode.annotate(
        f"A (+OTA): {fc_a:.1f} kHz\nB (Open): {fc_b:.1f} kHz",
        xy=(fc_a, -3.01),
        xytext=(620.0, -1.5),
        fontsize=7.6,
        fontweight="bold",
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.22", fc="#F0FDFA", ec=C["teal"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["teal"], lw=1.0, connectionstyle="arc3,rad=-0.12"),
    )
    ax_bode.annotate(
        f"E ($R_L$=100kΩ): {g_dc_e:.1f} dB\n(Passband Loss)",
        xy=(39.1, bode_all["caseE"]["mag_dB"][0]),
        xytext=(16.2, -16.2),
        fontsize=7.5,
        fontweight="bold",
        color="#5B21B6",
        bbox=dict(boxstyle="round,pad=0.20", fc="#F5F3FF", ec="#7C3AED", lw=0.9),
        arrowprops=dict(arrowstyle="->", color="#7C3AED", lw=1.0),
    )

    ax_bode.set_xlim(15.0, 4000.0)
    ax_bode.set_ylim(-41.5, 7.2)
    ax_bode.set_xlabel("Frequency (kHz)")
    ax_bode.set_ylabel("Magnitude |H(f)| (dB)")
    ax_bode.set_title("(a) 11-Tone Multisine Bode Response")
    ax_bode.legend(loc="lower left", fontsize=7.2, framealpha=0.96)

    # ------------------------------------------------------------------
    # Panel 2: Time-Domain Vout(t) at 58.59375 kHz (2 Steady Cycles)
    # ------------------------------------------------------------------
    t0_58, t1_58 = 42.667, 76.800  # 2 exact periods of 58.59375 kHz
    t_a58 = t58_all["caseA"]["t_us"]
    m_in58 = (t_a58 >= t0_58) & (t_a58 <= t1_58)
    ax_58k.plot(t_a58[m_in58], t58_all["caseA"]["vin"][m_in58], ":", color="#64748B", lw=1.35, label="VIN (400 mVpp)")

    for cid, _, short_lbl, col, ls, _ in CASE_META:
        d = t58_all[cid]
        m = (d["t_us"] >= t0_58) & (d["t_us"] <= t1_58)
        lw = 2.1 if cid in ("caseA", "caseB") else 1.75
        zord = 4 if cid == "caseB" else (3 if cid == "caseA" else 2)
        ax_58k.plot(d["t_us"][m], d["vout"][m], linestyle=ls, color=col, lw=lw, zorder=zord,
                    label=f"{short_lbl.split('|')[0].strip()}: {d['vout_pp_mV']:.0f} mVpp")

    ax_58k.text(
        43.4, 0.592,
        "Case B overlaps Case A | Case C (~10% drop) can fool eye\nCases D & E collapse severely (-54% and -87%)",
        fontsize=7.6,
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.25", fc="#F8FAFC", ec="#94A3B8", lw=0.8),
    )
    ax_58k.set_xlim(t0_58, t1_58)
    ax_58k.set_ylim(0.575, 1.245)
    ax_58k.set_xlabel("Time (µs)")
    ax_58k.set_ylabel("Output Voltage $V_{out}(t)$ (V)")
    ax_58k.set_title("(b) Transient @ $f_{in}$ = 58.59 kHz (Passband)")
    ax_58k.legend(loc="upper center", ncol=2, fontsize=7.3, framealpha=0.96)

    # ------------------------------------------------------------------
    # Panel 3: Time-Domain Vout(t) at 150.0 kHz (3 Steady Cycles)
    # ------------------------------------------------------------------
    t0_150, t1_150 = 40.0, 60.0  # 3 exact periods of 150 kHz
    t_a150 = t150_all["caseA"]["t_us"]
    m_in150 = (t_a150 >= t0_150) & (t_a150 <= t1_150)
    ax_150k.plot(t_a150[m_in150], t150_all["caseA"]["vin"][m_in150], ":", color="#64748B", lw=1.35, label="VIN (400 mVpp)")

    for cid, _, short_lbl, col, ls, _ in CASE_META:
        d = t150_all[cid]
        m = (d["t_us"] >= t0_150) & (d["t_us"] <= t1_150)
        lw = 2.1 if cid in ("caseA", "caseB") else 1.75
        zord = 4 if cid == "caseB" else (3 if cid == "caseA" else 2)
        ax_150k.plot(d["t_us"][m], d["vout"][m], linestyle=ls, color=col, lw=lw, zorder=zord,
                     label=f"{short_lbl.split('|')[0].strip()}: {d['vout_pp_mV']:.0f} mVpp")

    ax_150k.text(
        40.4, 0.592,
        "Case C drops -31% vs A (215 mVpp) | Case D -75% (79 mVpp)\nCase E collapses to 51 mVpp (24%/cycle $R_L$ droop)",
        fontsize=7.6,
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.25", fc="#FEF2F2", ec=C["crimson"], lw=0.8),
    )
    ax_150k.set_xlim(t0_150, t1_150)
    ax_150k.set_ylim(0.575, 1.245)
    ax_150k.set_xlabel("Time (µs)")
    ax_150k.set_ylabel("Output Voltage $V_{out}(t)$ (V)")
    ax_150k.set_title("(c) Transient @ $f_{in}$ = 150.0 kHz (Near $f_c$)")
    ax_150k.legend(loc="upper center", ncol=2, fontsize=7.3, framealpha=0.96)

    # ------------------------------------------------------------------
    # Bottom Strip: Quantitative Verification Summary Table
    # ------------------------------------------------------------------
    ax_tbl.axis("off")
    col_labels = [
        "Configuration (sky130A TT, 27°C)",
        "$G_{DC}$ (dB)",
        "$f_c$ (kHz)",
        "$\\Delta f_c$ vs Golden\n(187.67 kHz)",
        "|H(39.1 kHz)|\n(dB)",
        "|H(1.56 MHz)|\n(dB)",
        "|H(3.13 MHz)|\n(dB)",
        "$V_{pp}$ @ 58.6k\n(mV)",
        "$V_{pp}$ @ 150k\n(mV)",
        "Verification Gate\n(|$\\Delta f_c$|<5%, $G_{DC}$≈0)",
    ]
    rows = []
    cell_colors = []
    for cid, full_lbl, _, _, _, _ in CASE_META:
        b = bode_all[cid]
        t58 = t58_all[cid]
        t150 = t150_all[cid]
        gate_str = "PASS" if b["pass_gate"] else "FAIL"
        if cid == "caseE":
            fc_str = f"{b['fc_Hz']/1e3:.1f} (rel)"
            dfc_str = f"{b['fc_err_vs_golden_pct']:+.1f}%"
            gate_str = "FAIL (-19.5 dB)"
        else:
            fc_str = f"{b['fc_Hz']/1e3:.2f}"
            dfc_str = f"{b['fc_err_vs_golden_pct']:+.2f}%"
        rows.append([
            full_lbl,
            f"{b['G_DC_dB']:+.2f}",
            fc_str,
            dfc_str,
            f"{b['gain_39k_dB']:+.2f}",
            f"{b['gain_1p56M_dB']:+.2f}",
            f"{b['gain_3p12M_dB']:+.2f}",
            f"{t58['vout_pp_mV']:.1f}",
            f"{t150['vout_pp_mV']:.1f}",
            gate_str,
        ])
        bg = "#F0FDFA" if b["pass_gate"] else "#FFFFFF"
        rc = [bg] * 9 + ["#CCFBF1" if b["pass_gate"] else "#FEE2E2"]
        cell_colors.append(rc)

    tbl = ax_tbl.table(
        cellText=rows,
        colLabels=col_labels,
        cellColours=cell_colors,
        colColours=["#E2E8F0"] * len(col_labels),
        loc="center",
        cellLoc="center",
    )
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.3)
    tbl.scale(1.0, 1.65)
    col_widths = [0.24, 0.065, 0.075, 0.095, 0.08, 0.08, 0.08, 0.08, 0.08, 0.125]
    for (r, c_idx), cell in tbl.get_celld().items():
        cell.set_edgecolor("#CBD5E1")
        cell.set_linewidth(0.8)
        cell.set_width(col_widths[c_idx])
        if r == 0:
            cell.set_height(0.22)
            cell.set_text_props(weight="bold", color="#0F172A")
        else:
            cell.set_height(0.14)
            if c_idx == 0:
                cell.set_text_props(ha="left", weight="bold" if r == 1 else "normal", color="#0F172A")
            elif c_idx == 9:
                txt = cell.get_text().get_text()
                cell.set_text_props(weight="bold", color="#0F766E" if "PASS" in txt else "#B91C1C")

    fig.suptitle(
        "Controlled Ngspice Ablation: Impact of Removing 5T-OTA Buffer (ota_5t) from top_sc_lpf (sky130A TT, 27°C)",
        fontsize=13.5,
        fontweight="bold",
        color="#0F172A",
        y=0.97,
    )

    FIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_PATH, dpi=300, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)


def main() -> int:
    bode_all, t58_all, t150_all = {}, {}, {}
    summary = {"fc_golden_Hz": FC_GOLDEN, "cases": {}}

    for cid, full_lbl, _, _, _, _ in CASE_META:
        b = analyze_bode_case(cid)
        t58 = analyze_tran_58k(cid)
        t150 = analyze_tran_150k(cid)
        bode_all[cid] = b
        t58_all[cid] = t58
        t150_all[cid] = t150
        summary["cases"][cid] = {
            "description": full_lbl,
            "bode": b,
            "tran_58k": {k: v for k, v in t58.items() if k not in ("t_us", "vin", "vout")},
            "tran_150k": {k: v for k, v in t150.items() if k not in ("t_us", "vin", "vout")},
        }

    JSON_PATH.write_text(json.dumps(summary, indent=2))
    make_comparison_figure(bode_all, t58_all, t150_all)
    print(f"[OK] Saved metrics JSON -> {JSON_PATH}")
    print(f"[OK] Saved 300-DPI PNG -> {FIG_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
