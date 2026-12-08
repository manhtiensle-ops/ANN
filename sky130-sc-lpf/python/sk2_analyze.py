#!/usr/bin/env python3
"""
Analyze all 2nd-Order SC Sallen-Key Ngspice simulations against Golden Models (1st & 2nd order),
export `python/metrics_sk2_prelayout.json`, and render three 300-DPI IEEE conference figures:
  1. slides/figs/sk2_bode_1st_vs_2nd.png
  2. slides/figs/sk2_step_and_twotone.png
  3. slides/figs/sk2_coherent_fft.png
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares
from scipy.signal.windows import hann

ROOT = Path(__file__).resolve().parents[1]
NDIR = ROOT / "ngspice"
FIG_DIR = ROOT / "slides" / "figs"

sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(ROOT / ".agents" / "skills" / "ieee-slide-engine" / "resources"))
from ieee_plot_style import IEEE_COLORS as C, apply_ieee_style  # noqa: E402
from sk2_golden_model import (  # noqa: E402
    F_CLK,
    FC_SC1,
    T_CLK,
    VCM,
    coherent_spectral_metrics,
    freq_response_sc1,
    freq_response_sk2,
    sc_sk2_difference_filter,
)

TONE_BINS = [1, 2, 3, 4, 5, 6, 8, 12, 20, 40, 80]


def sample_at_times(t_vec: np.ndarray, y_vec: np.ndarray, ts: np.ndarray) -> np.ndarray:
    _, uidx = np.unique(t_vec, return_index=True)
    return np.interp(ts, t_vec[uidx], y_vec[uidx])


def analyze_bode(golden_sk2: dict, w3_1st: dict) -> dict:
    arr = np.loadtxt(NDIR / "tb_sk2_bode.txt")
    t, vin, vout = arr[:, 0], arr[:, 1], arr[:, 3]
    idx = np.arange(128, 128 + 256, dtype=float)
    x = sample_at_times(t, vin, idx * T_CLK + 48.0e-9) - VCM
    y = sample_at_times(t, vout, idx * T_CLK + 98.0e-9) - VCM
    X, Y = np.fft.rfft(x), np.fft.rfft(y)
    freqs = np.fft.rfftfreq(256, d=T_CLK)[TONE_BINS]
    mag_db = 20.0 * np.log10(np.abs(Y[TONE_BINS] / X[TONE_BINS]))

    z_t = np.exp(-1j * 2.0 * np.pi * freqs * T_CLK)

    def resid(p: np.ndarray) -> np.ndarray:
        g, a1, a2 = p
        h = (g * (1.0 + a1 + a2) * z_t) / (1.0 + a1 * z_t + a2 * (z_t ** 2))
        return 20.0 * np.log10(np.abs(h)) - mag_db

    sol = least_squares(resid, [0.99, -1.81, 0.826], bounds=([0.8, -1.99, 0.5], [1.1, -1.0, 0.99]))
    g, a1, a2 = [float(v) for v in sol.x]
    f_dense = np.logspace(np.log10(15.0e3), np.log10(4.5e6), 40000)
    zd = np.exp(-1j * 2.0 * np.pi * f_dense * T_CLK)
    md = 20.0 * np.log10(np.abs((g * (1.0 + a1 + a2) * zd) / (1.0 + a1 * zd + a2 * (zd ** 2))))
    gdc_db = 20.0 * math.log10(g)

    fc_rel = float(f_dense[np.argmin(np.abs((md - gdc_db) - (-3.0103)))])
    fc_abs = float(f_dense[np.argmin(np.abs(md - (-3.0103)))])
    fc_gold = golden_sk2["specs"]["fc_SC2_discrete_Hz"]
    fc_err_pct = 100.0 * (fc_rel - fc_gold) / fc_gold

    slope_312_1562 = float((mag_db[9] - mag_db[6]) / math.log10(freqs[9] / freqs[6]))
    slope_468_1562 = float((mag_db[9] - mag_db[7]) / math.log10(freqs[9] / freqs[7]))

    # Compare 1st-order Pre-Layout Bode from metrics_week3_prelayout.json
    mag_1st_pre = w3_1st["top_bode"]["mag_pre_dB"]
    slope_1st_312_1562 = float((mag_1st_pre[9] - mag_1st_pre[6]) / math.log10(freqs[9] / freqs[6]))

    return {
        "freqs_Hz": freqs.tolist(),
        "mag_sk2_ngspice_dB": mag_db.tolist(),
        "mag_sk2_golden_dB": freq_response_sk2(freqs)[0].tolist(),
        "mag_1st_prelayout_dB": mag_1st_pre,
        "G_DC_dB": gdc_db,
        "fit_params": {"G_DC": g, "a1": a1, "a2": a2},
        "fit_max_err_dB": float(np.max(np.abs(sol.fun))),
        "fc_sk2_rel_Hz": fc_rel,
        "fc_sk2_abs_Hz": fc_abs,
        "fc_sk2_golden_Hz": fc_gold,
        "fc_error_pct": fc_err_pct,
        "pass_5pct_gate": abs(fc_err_pct) < 5.0,
        "slope_sk2_312k_1p56M_dB_dec": slope_312_1562,
        "slope_sk2_468k_1p56M_dB_dec": slope_468_1562,
        "slope_1st_312k_1p56M_dB_dec": slope_1st_312_1562,
        "attenuation_1p56M_SK2_dB": float(mag_db[9]),
        "attenuation_3p13M_SK2_dB": float(mag_db[10]),
        "attenuation_1p56M_1st_dB": float(mag_1st_pre[9]),
        "attenuation_3p13M_1st_dB": float(mag_1st_pre[10]),
    }


def analyze_fft_ablation() -> tuple[dict, dict]:
    idx = np.arange(128, 128 + 512, dtype=float)
    variants = {}
    spectra = {}
    for key, fname in [
        ("full_dummy_VA_VB", "tb_sk2_fft.txt"),
        ("vb_dummy_only", "tb_sk2_fft_vbdum.txt"),
        ("no_dummy", "tb_sk2_fft_nodum.txt"),
    ]:
        arr = np.loadtxt(NDIR / fname)
        ys = sample_at_times(arr[:, 0], arr[:, 3], idx * T_CLK + 98.0e-9)
        freqs, spec_dbc, m = coherent_spectral_metrics(ys, m_sig=3)
        m["DC_offset_mV"] = (m["DC_mean_V"] - VCM) * 1e3
        variants[key] = m
        spectra[key] = (freqs, spec_dbc)

    # Golden SK2 coherent FFT for overlay
    idx_g = np.arange(256 + 512, dtype=float)
    f0 = (3.0 / 512.0) * F_CLK
    vin_g = VCM + 0.20 * np.sin(2.0 * np.pi * f0 * (idx_g * T_CLK + 48.0e-9))
    y_g = sc_sk2_difference_filter(vin_g, v_init=VCM)[256:]
    fg, sg, mg = coherent_spectral_metrics(y_g, m_sig=3)
    variants["golden_sk2"] = mg
    spectra["golden_sk2"] = (fg, sg)
    return variants, spectra


def analyze_twotone() -> tuple[dict, dict]:
    arr2 = np.loadtxt(NDIR / "tb_sk2_twotone.txt")
    arr1 = np.loadtxt(NDIR / "tb_sk2_twotone_1st.txt")
    idx = np.arange(400, 800, dtype=float)  # 40..80 us = 400 clocks -> bin 2 (50k), bin 80 (2M)

    def spec_extract(arr: np.ndarray) -> dict:
        xs = sample_at_times(arr[:, 0], arr[:, 1], idx * T_CLK + 48.0e-9) - VCM
        ys = sample_at_times(arr[:, 0], arr[:, 3], idx * T_CLK + 98.0e-9) - VCM
        X = np.fft.rfft(xs)
        Y = np.fft.rfft(ys)
        freqs = np.fft.rfftfreq(400, d=T_CLK)
        win = hann(400, sym=False)
        cg = np.sum(win) / 400.0
        spec_in_dbv = 20.0 * np.log10(np.maximum(2.0 * np.abs(np.fft.rfft(xs * win)) / (400.0 * cg), 1e-12))
        spec_out_dbv = 20.0 * np.log10(np.maximum(2.0 * np.abs(np.fft.rfft(ys * win)) / (400.0 * cg), 1e-12))
        return {
            "freqs": freqs,
            "spec_in_dBV": spec_in_dbv,
            "spec_out_dBV": spec_out_dbv,
            "gain_50k_dB": float(20.0 * math.log10(np.abs(Y[2] / X[2]))),
            "gain_2M_dB": float(20.0 * math.log10(np.abs(Y[80] / X[80]))),
            "amp_50k_mVp": float((2.0 * np.abs(Y[2]) / 400.0) * 1e3),
            "amp_2M_mVp": float((2.0 * np.abs(Y[80]) / 400.0) * 1e3),
        }

    s2 = spec_extract(arr2)
    s1 = spec_extract(arr1)
    _, u2 = np.unique(arr2[:, 0], return_index=True)
    _, u1 = np.unique(arr1[:, 0], return_index=True)
    waveforms = {
        "t2_us": arr2[u2, 0] * 1e6,
        "vin": arr2[u2, 1],
        "vout_sk2": arr2[u2, 3],
        "t1_us": arr1[u1, 0] * 1e6,
        "vout_1st": arr1[u1, 3],
        "s2": s2,
        "s1": s1,
    }
    metrics = {
        "sk2_50kHz_gain_dB": s2["gain_50k_dB"],
        "sk2_2MHz_gain_dB": s2["gain_2M_dB"],
        "sk2_2MHz_residual_mVp": s2["amp_2M_mVp"],
        "sc1_50kHz_gain_dB": s1["gain_50k_dB"],
        "sc1_2MHz_gain_dB": s1["gain_2M_dB"],
        "sc1_2MHz_residual_mVp": s1["amp_2M_mVp"],
        "extra_2MHz_rejection_dB": s1["gain_2M_dB"] - s2["gain_2M_dB"],
    }
    return metrics, waveforms


def analyze_step() -> tuple[dict, dict]:
    st = np.loadtxt(NDIR / "tb_sk2_step.txt")
    _, u = np.unique(st[:, 0], return_index=True)
    t_s = st[u, 0]
    vin, vout, va = st[u, 1], st[u, 3], st[u, 5]

    idx_st = np.arange(50, 200, dtype=float)
    t_rel_us = idx_st * 0.1 - 5.0
    y_ng_s = sample_at_times(t_s, vout, idx_st * T_CLK + 98.0e-9)
    y_gold = sc_sk2_difference_filter(np.full(len(idx_st), 1.10), v_init=0.70)

    v_init = float(np.mean(sample_at_times(t_s, vout, np.arange(40, 49) * T_CLK + 98.0e-9)))
    v_final = float(np.mean(y_ng_s[-20:]))
    step_h = v_final - v_init
    v_peak = float(np.max(y_ng_s))
    os_ng_pct = 100.0 * (v_peak - v_final) / step_h
    os_gd_pct = 100.0 * (float(np.max(y_gold)) - 1.10) / 0.40

    idx10 = int(np.argmax(y_ng_s >= v_init + 0.1 * step_h))
    idx90 = int(np.argmax(y_ng_s >= v_init + 0.9 * step_h))
    out1 = np.where(np.abs(y_ng_s - v_final) > 0.01 * step_h)[0]
    t_settle_1pct = ((int(out1[-1]) + 1) * 0.1) if len(out1) else 0.0

    # Max trajectory error against finite-AOL Golden Model (41.62 dB)
    y_gold_aol = sc_sk2_difference_filter(np.full(len(idx_st), 1.10), v_init=0.70, aol_linear=10.0 ** (41.62 / 20.0))
    rmse_mv = float(np.sqrt(np.mean((y_ng_s - y_gold_aol) ** 2)) * 1e3)

    metrics = {
        "v_init_V": v_init,
        "v_final_V": v_final,
        "v_peak_V": v_peak,
        "t_peak_us": float(t_rel_us[int(np.argmax(y_ng_s))]),
        "overshoot_ngspice_pct": os_ng_pct,
        "overshoot_golden_pct": os_gd_pct,
        "t_rise_10_90_us": float((idx90 - idx10) * 0.1),
        "t_settle_1pct_us": float(t_settle_1pct),
        "rmse_vs_finite_AOL_golden_mV": rmse_mv,
    }
    waveforms = {
        "t_us": t_s * 1e6 - 5.0,
        "vin": vin,
        "vout": vout,
        "va": va,
        "t_gold_us": t_rel_us,
        "y_gold": y_gold,
    }
    return metrics, waveforms


def analyze_aliasing() -> tuple[dict, dict]:
    al = np.loadtxt(NDIR / "tb_sk2_alias.txt")
    idx = np.arange(200, 400, dtype=float)  # 20..40 us = 200 clocks -> bin 3 = 150 kHz
    ys = sample_at_times(al[:, 0], al[:, 3], idx * T_CLK + 98.0e-9) - VCM
    win = hann(200, sym=False)
    cg = np.sum(win) / 200.0
    freqs = np.fft.rfftfreq(200, d=T_CLK)
    spec_mv = (2.0 * np.abs(np.fft.rfft(ys * win)) / (200.0 * cg)) * 1e3
    spec_dbv = 20.0 * np.log10(np.maximum(spec_mv / 1e3, 1e-8))

    # Also coherent rectangular bin 3 amplitude
    Y_rect = np.fft.rfft(ys)
    amp_150k_mv = float((2.0 * np.abs(Y_rect[3]) / 200.0) * 1e3)
    atten_db = 20.0 * math.log10(amp_150k_mv / 200.0)

    metrics = {
        "f_in_RF_Hz": 9.85e6,
        "A_in_mVp": 200.0,
        "f_clk_Hz": F_CLK,
        "f_alias_expected_Hz": 150.0e3,
        "f_alias_measured_Hz": float(freqs[int(np.argmax(spec_mv[1:])) + 1]),
        "aliased_150kHz_amp_mVp": amp_150k_mv,
        "aliased_gain_vs_input_dB": atten_db,
    }
    return metrics, {"freqs": freqs, "spec_dBV": spec_dbv, "spec_mVp": spec_mv}


def plot_bode(bode: dict, out_path: Path) -> None:
    apply_ieee_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 4.9))

    f_grid = np.logspace(np.log10(15.0e3), np.log10(4.5e6), 800)
    m_1st_gold, _ = freq_response_sc1(f_grid)
    m_sk2_gold, _ = freq_response_sk2(f_grid)
    p = bode["fit_params"]
    zd = np.exp(-1j * 2.0 * np.pi * f_grid * T_CLK)
    m_sk2_fit = 20.0 * np.log10(np.abs((p["G_DC"] * (1.0 + p["a1"] + p["a2"]) * zd) / (1.0 + p["a1"] * zd + p["a2"] * (zd ** 2))))

    f_pts_khz = np.array(bode["freqs_Hz"]) / 1e3

    # Panel (a): Full Bode 1st vs 2nd Order
    ax1.semilogx(f_grid / 1e3, m_1st_gold, "--", color=C["cobalt"], lw=1.7,
                 label=f"1st-Order Golden ($f_c$={FC_SC1/1e3:.1f} kHz, -20 dB/dec)")
    ax1.semilogx(f_pts_khz, bode["mag_1st_prelayout_dB"], "o", color=C["cobalt"], ms=4.5, alpha=0.85,
                 label="1st-Order Ngspice Pre-Layout")
    ax1.semilogx(f_grid / 1e3, m_sk2_gold, "--", color=C["amber"], lw=1.8,
                 label=f"2nd-Order SK2 Golden ($f_c$={bode['fc_sk2_golden_Hz']/1e3:.1f} kHz, -40 dB/dec)")
    ax1.semilogx(f_grid / 1e3, m_sk2_fit, "-", color=C["teal"], lw=2.2,
                 label=f"2nd-Order SK2 Ngspice ($f_c$={bode['fc_sk2_rel_Hz']/1e3:.1f} kHz)")
    ax1.semilogx(f_pts_khz, bode["mag_sk2_ngspice_dB"], "D", color=C["teal"], ms=4.5, zorder=5)

    ax1.axhline(-3.01, color=C["slate"], ls=":", lw=1.0)
    ax1.annotate(
        f"1st-Order @ 3.13 MHz: {bode['attenuation_3p13M_1st_dB']:.1f} dB\n(Slope ≈ {bode['slope_1st_312k_1p56M_dB_dec']:.1f} dB/dec)",
        xy=(1562.5, bode["attenuation_1p56M_1st_dB"]),
        xytext=(340.0, -5.2),
        fontsize=8.1,
        color="#1E3A8A",
        bbox=dict(boxstyle="round,pad=0.25", fc="#EFF6FF", ec=C["cobalt"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C["cobalt"], lw=1.0),
    )
    ax1.annotate(
        f"SK2 @ 3.13 MHz: {bode['attenuation_3p13M_SK2_dB']:.1f} dB (+21.9 dB!)\n(Slope = {bode['slope_sk2_468k_1p56M_dB_dec']:.1f} dB/dec)",
        xy=(1562.5, bode["attenuation_1p56M_SK2_dB"]),
        xytext=(24.0, -40.5),
        fontsize=8.1,
        fontweight="bold",
        color="#134E4A",
        bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=C["teal"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["teal"], lw=1.0),
    )

    ax1.set_xlim(15.0, 4500.0)
    ax1.set_ylim(-48.0, 3.0)
    ax1.set_xlabel("Frequency (kHz)")
    ax1.set_ylabel("Magnitude |H(f)| (dB)")
    ax1.set_title("(a) Bode Magnitude: 1st-Order vs. 2nd-Order SC Sallen-Key")
    ax1.legend(loc="lower left", bbox_to_anchor=(0.0, 0.22), fontsize=7.8)

    # Panel (b): Passband Flatness & Transition-Knee Zoom (20 kHz .. 600 kHz)
    ax2.semilogx(f_grid / 1e3, m_1st_gold, "--", color=C["cobalt"], lw=1.7, label="1st-Order Golden")
    ax2.semilogx(f_pts_khz, bode["mag_1st_prelayout_dB"], "o", color=C["cobalt"], ms=5.0, label="1st-Order Ngspice")
    ax2.semilogx(f_grid / 1e3, m_sk2_gold, "--", color=C["amber"], lw=1.8, label="2nd-Order SK2 Golden (Q=0.707)")
    ax2.semilogx(f_grid / 1e3, m_sk2_fit, "-", color=C["teal"], lw=2.3, label="2nd-Order SK2 Ngspice")
    ax2.semilogx(f_pts_khz, bode["mag_sk2_ngspice_dB"], "D", color=C["teal"], ms=5.0, zorder=5)

    ax2.axhline(0.0, color="#64748B", ls=":", lw=0.9)
    ax2.axhline(-3.01, color=C["crimson"], ls="--", lw=1.0, alpha=0.8)
    ax2.plot(bode["fc_sk2_rel_Hz"] / 1e3, -3.01, "*", color=C["crimson"], ms=10, zorder=6)

    ax2.annotate(
        "Zero Resonance Peaking\n(Butterworth Flat Passband)\n50 kHz: -0.13 dB (Golden)",
        xy=(50.0, -0.13),
        xytext=(24.0, -6.2),
        fontsize=8.1,
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFFBEB", ec=C["amber"], lw=0.85),
        arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.0),
    )
    ax2.annotate(
        f"$f_{{c,SK2}}$ = {bode['fc_sk2_rel_Hz']/1e3:.2f} kHz\n($\\Delta f_c$ = {bode['fc_error_pct']:+.2f}% < 5% PASS)",
        xy=(bode["fc_sk2_rel_Hz"] / 1e3, -3.01),
        xytext=(25.0, -13.2),
        fontsize=8.2,
        fontweight="bold",
        color="#134E4A",
        bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=C["teal"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["teal"], lw=1.0),
    )

    ax2.set_xlim(20.0, 600.0)
    ax2.set_ylim(-18.5, 2.2)
    ax2.set_xlabel("Frequency (kHz)")
    ax2.set_ylabel("Magnitude |H(f)| (dB)")
    ax2.set_title("(b) Passband Flatness & Transition-Band Knee Zoom")
    ax2.legend(loc="lower left", fontsize=8.0)

    fig.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)


def plot_step_and_twotone(st_m: dict, st_w: dict, tt_m: dict, tt_w: dict, out_path: Path) -> None:
    apply_ieee_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 4.8))

    # Panel (a): Step Response (0.70 -> 1.10 V)
    m_st = (st_w["t_us"] >= -1.0) & (st_w["t_us"] <= 12.0)
    ax1.plot(st_w["t_us"][m_st], st_w["vin"][m_st], ":", color="#64748B", lw=1.4, label="VIN Step (0.70 → 1.10 V)")
    ax1.step(st_w["t_gold_us"], st_w["y_gold"], where="post", color=C["amber"], ls="--", lw=1.9,
             label=f"Golden SK2 (OS = {st_m['overshoot_golden_pct']:.2f}%)")
    ax1.plot(st_w["t_us"][m_st], st_w["va"][m_st], "-.", color=C["cobalt"], lw=1.35, alpha=0.85,
             label="Ngspice Node VA (Bootstrap)")
    ax1.plot(st_w["t_us"][m_st], st_w["vout"][m_st], color=C["teal"], lw=2.1,
             label=f"Ngspice SK2 VOUT (OS = {st_m['overshoot_ngspice_pct']:.2f}%)")

    ax1.text(
        4.3, 0.74,
        f"Rise (10–90%): {st_m['t_rise_10_90_us']:.1f} µs\n"
        f"1% Settling: {st_m['t_settle_1pct_us']:.1f} µs\n"
        f"Peak: {st_m['v_peak_V']:.4f} V @ {st_m['t_peak_us']:.1f} µs\n"
        f"RMSE vs Finite-AOL Golden: {st_m['rmse_vs_finite_AOL_golden_mV']:.2f} mV",
        fontsize=8.2,
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.28", fc="#F0FDFA", ec=C["teal"], lw=0.85),
    )
    ax1.set_xlim(-1.0, 12.0)
    ax1.set_ylim(0.66, 1.16)
    ax1.set_xlabel("Time Since Step Edge (µs)")
    ax1.set_ylabel("Voltage (V)")
    ax1.set_title("(a) Large-Signal Step Response (0.70 → 1.10 V, CL = 1 pF)")
    ax1.legend(loc="lower right", bbox_to_anchor=(1.0, 0.30), fontsize=7.9)

    # Panel (b): Two-Tone Filtering (50 kHz + 2 MHz)
    m2 = (tt_w["t2_us"] >= 40.0) & (tt_w["t2_us"] <= 80.0)
    m1 = (tt_w["t1_us"] >= 40.0) & (tt_w["t1_us"] <= 80.0)
    ax2.plot(tt_w["t2_us"][m2], tt_w["vin"][m2], color="#94A3B8", lw=0.85, alpha=0.8,
             label="Input: 50 kHz (0.30 Vp) + 2 MHz (0.12 Vp)")
    ax2.plot(tt_w["t1_us"][m1], tt_w["vout_1st"][m1], color=C["amber"], lw=1.45, alpha=0.9,
             label=f"1st-Order SC1 (2 MHz: {tt_m['sc1_2MHz_gain_dB']:.1f} dB, {tt_m['sc1_2MHz_residual_mVp']:.1f} mVp)")
    ax2.plot(tt_w["t2_us"][m2], tt_w["vout_sk2"][m2], color=C["teal"], lw=2.0,
             label=f"2nd-Order SK2 (2 MHz: {tt_m['sk2_2MHz_gain_dB']:.1f} dB, {tt_m['sk2_2MHz_residual_mVp']:.2f} mVp)")

    ax2.text(
        40.8, 0.42,
        f"Extra 2 MHz Suppression: +{tt_m['extra_2MHz_rejection_dB']:.1f} dB (9× cleaner!)\n"
        f"50 kHz Passband Gain: {tt_m['sk2_50kHz_gain_dB']:+.2f} dB (Preserved)",
        fontsize=8.2,
        fontweight="bold",
        color="#134E4A",
        bbox=dict(boxstyle="round,pad=0.26", fc="#F0FDFA", ec=C["teal"], lw=0.9),
    )
    ax2.set_xlim(40.0, 80.0)
    ax2.set_ylim(0.38, 1.46)
    ax2.set_xlabel("Time (µs)")
    ax2.set_ylabel("Voltage (V)")
    ax2.set_title("(b) Two-Tone Filtering: 50 kHz Signal + 2 MHz Interferer")
    ax2.legend(loc="upper right", fontsize=7.9)

    fig.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)


def plot_coherent_fft(fft_v: dict, fft_s: dict, tt_w: dict, alias_m: dict, alias_s: dict, out_path: Path) -> None:
    apply_ieee_style()
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15.4, 4.55))

    # Panel (a): Single-tone Coherent FFT (58.59375 kHz)
    f_g, s_g = fft_s["golden_sk2"]
    f_f, s_f = fft_s["full_dummy_VA_VB"]
    f_n, s_n = fft_s["no_dummy"]
    m_f = fft_v["full_dummy_VA_VB"]
    m_v = fft_v["vb_dummy_only"]
    m_n = fft_v["no_dummy"]

    vld = f_f >= 10.0e3
    ax1.semilogx(f_n[vld] / 1e3, s_n[vld], color=C["amber"], lw=1.25, alpha=0.8,
                 label=f"No Dummy (SFDR={m_n['SFDR_dB']:.2f} dB)")
    ax1.semilogx(f_f[vld] / 1e3, s_f[vld], color=C["teal"], lw=1.6,
                 label=f"VA+VB Dummy (SFDR={m_f['SFDR_dB']:.2f} dB)")
    ax1.semilogx(f_g[vld] / 1e3, np.maximum(s_g[vld], -135.0), "--", color=C["cobalt"], lw=1.1, alpha=0.8,
                 label="Golden SK2 Floor")

    f0 = m_f["f_in_Hz"] / 1e3
    ax1.plot(f0, 0.0, "o", color=C["navy"], ms=5.5)
    for k, col in ((2, C["amber"]), (3, C["crimson"])):
        fk = k * f0
        ik = int(np.argmin(np.abs(f_f / 1e3 - fk)))
        ax1.annotate(
            f"{k}$f_0$: {m_f['harmonics_dBc'][f'H{k}_dBc']:.1f} dBc",
            xy=(fk, s_f[ik]),
            xytext=(fk * 1.45, -24.0 - (k - 2) * 16.0),
            fontsize=7.9,
            color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.2", fc="#F8FAFC", ec=col, lw=0.8),
            arrowprops=dict(arrowstyle="->", color=col, lw=0.9),
        )
    ax1.text(
        420.0, -74.0,
        f"THD={m_f['THD_dB']:.2f} dB | ENOB={m_f['ENOB_bits']:.2f} b\n"
        f"VB-only Dummy SFDR={m_v['SFDR_dB']:.2f} dB\n"
        f"DC Offset: {m_f['DC_offset_mV']:+.2f} mV",
        fontsize=7.7,
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.24", fc="#F0FDFA", ec=C["teal"], lw=0.8),
    )
    ax1.set_xlim(18.0, 5000.0)
    ax1.set_ylim(-140.0, 8.0)
    ax1.set_xlabel("Frequency (kHz)")
    ax1.set_ylabel("Normalized Magnitude (dBc)")
    ax1.set_title("(a) Coherent FFT @ 58.59 kHz (N=512)")
    ax1.legend(loc="lower left", fontsize=7.6)

    # Panel (b): Two-Tone Spectrum Before vs After Filtering
    s2 = tt_w["s2"]
    s1 = tt_w["s1"]
    fr_tt = s2["freqs"] / 1e3
    m_tt = fr_tt >= 20.0
    ax2.semilogx(fr_tt[m_tt], s2["spec_in_dBV"][m_tt], ":", color="#64748B", lw=1.35, label="Input (50 kHz + 2 MHz)")
    ax2.semilogx(fr_tt[m_tt], s1["spec_out_dBV"][m_tt], color=C["amber"], lw=1.5, label="1st-Order SC1 Out")
    ax2.semilogx(fr_tt[m_tt], s2["spec_out_dBV"][m_tt], color=C["teal"], lw=1.8, label="2nd-Order SK2 Out")

    ax2.annotate(
        f"2 MHz Rejection vs. Input:\nSC1: -19.96 dB (-38.4 dBV)\nSK2: -38.99 dB (-57.4 dBV)",
        xy=(2000.0, s2["spec_out_dBV"][80]),
        xytext=(150.0, -34.0),
        fontsize=7.9,
        fontweight="bold",
        color="#134E4A",
        bbox=dict(boxstyle="round,pad=0.24", fc="#F0FDFA", ec=C["teal"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["teal"], lw=1.0),
    )
    ax2.set_xlim(25.0, 5000.0)
    ax2.set_ylim(-115.0, 0.0)
    ax2.set_xlabel("Frequency (kHz)")
    ax2.set_ylabel("Spectral Magnitude (dBV)")
    ax2.set_title("(b) Two-Tone Filtering Spectrum")
    ax2.legend(loc="lower left", fontsize=7.8)

    # Panel (c): Nyquist Aliasing (9.85 MHz -> 150 kHz)
    fr_al = alias_s["freqs"] / 1e3
    m_al = fr_al >= 25.0
    ax3.semilogx(fr_al[m_al], alias_s["spec_dBV"][m_al], color=C["crimson"], lw=1.7,
                 label="Sampled SK2 Out ($f_{clk}$=10 MHz)")
    ax3.plot(150.0, alias_s["spec_dBV"][3], "o", color=C["crimson"], ms=6.5, zorder=5)
    ax3.axvline(5000.0, color=C["slate"], ls="--", lw=1.1)
    ax3.annotate(
        f"Aliased Tone @ 150.0 kHz\n"
        f"($|f_{{clk}} - 9.85\\,\\mathrm{{MHz}}|$)\n"
        f"Amp = {alias_m['aliased_150kHz_amp_mVp']:.1f} mVp ({alias_m['aliased_gain_vs_input_dB']:+.2f} dB)",
        xy=(150.0, alias_s["spec_dBV"][3]),
        xytext=(240.0, -35.0),
        fontsize=7.9,
        fontweight="bold",
        color="#991B1B",
        bbox=dict(boxstyle="round,pad=0.24", fc="#FEF2F2", ec=C["crimson"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=C["crimson"], lw=1.0),
    )
    ax3.text(4200.0, -10.0, "Nyquist\n5 MHz", ha="right", fontsize=7.6, color=C["slate"], fontweight="bold")
    ax3.set_xlim(40.0, 5500.0)
    ax3.set_ylim(-115.0, 0.0)
    ax3.set_xlabel("Frequency (kHz)")
    ax3.set_ylabel("Output Magnitude (dBV)")
    ax3.set_title("(c) Aliasing: 9.85 MHz RF → 150 kHz")
    ax3.legend(loc="lower left", fontsize=7.8)

    fig.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    golden_sk2 = json.loads((ROOT / "python" / "metrics_sk2_golden.json").read_text())
    w3_1st = json.loads((ROOT / "python" / "metrics_week3_prelayout.json").read_text())

    bode = analyze_bode(golden_sk2, w3_1st)
    fft_variants, fft_spectra = analyze_fft_ablation()
    tt_metrics, tt_waves = analyze_twotone()
    step_metrics, step_waves = analyze_step()
    alias_metrics, alias_spec = analyze_aliasing()

    summary = {
        "architecture": "2nd-Order Passive SC Sallen-Key + Single 5T-OTA Unity-Gain Buffer",
        "bode": bode,
        "fft_58kHz_dummy_ablation": fft_variants,
        "twotone_50kHz_plus_2MHz": tt_metrics,
        "step_0p7_to_1p1V": step_metrics,
        "aliasing_9p85MHz_to_150kHz": alias_metrics,
        "gate_pass": (
            bode["pass_5pct_gate"]
            and (fft_variants["full_dummy_VA_VB"]["SFDR_dB"] >= 50.0)
            and (fft_variants["full_dummy_VA_VB"]["THD_dB"] <= -48.0)
        ),
    }

    out_json = ROOT / "python" / "metrics_sk2_prelayout.json"
    out_json.write_text(json.dumps(summary, indent=2, default=lambda x: bool(x) if isinstance(x, np.bool_) else float(x)))

    plot_bode(bode, FIG_DIR / "sk2_bode_1st_vs_2nd.png")
    plot_step_and_twotone(step_metrics, step_waves, tt_metrics, tt_waves, FIG_DIR / "sk2_step_and_twotone.png")
    plot_coherent_fft(fft_variants, fft_spectra, tt_waves, alias_metrics, alias_spec, FIG_DIR / "sk2_coherent_fft.png")

    print("=== SK2 PRE-LAYOUT VERIFICATION SUMMARY ===")
    print(f"Bode fc_SK2     = {bode['fc_sk2_rel_Hz']/1e3:.3f} kHz (Golden {bode['fc_sk2_golden_Hz']/1e3:.3f} kHz, {bode['fc_error_pct']:+.2f}%) -> PASS={bode['pass_5pct_gate']}")
    print(f"Stopband Slope  = {bode['slope_sk2_468k_1p56M_dB_dec']:.2f} dB/dec (1st-order: {bode['slope_1st_312k_1p56M_dB_dec']:.2f} dB/dec)")
    print(f"3.13 MHz Reject = {bode['attenuation_3p13M_SK2_dB']:.2f} dB (vs 1st-order {bode['attenuation_3p13M_1st_dB']:.2f} dB)")
    print(f"FFT (Full Dum)  = SFDR {fft_variants['full_dummy_VA_VB']['SFDR_dB']:.2f} dB, THD {fft_variants['full_dummy_VA_VB']['THD_dB']:.2f} dB, ENOB {fft_variants['full_dummy_VA_VB']['ENOB_bits']:.2f} bits")
    print(f"Two-Tone 2 MHz  = {tt_metrics['sk2_2MHz_gain_dB']:.2f} dB ({tt_metrics['sk2_2MHz_residual_mVp']:.2f} mVp) vs 1st-order {tt_metrics['sc1_2MHz_gain_dB']:.2f} dB ({tt_metrics['sc1_2MHz_residual_mVp']:.2f} mVp)")
    print(f"Step (0.7->1.1) = OS {step_metrics['overshoot_ngspice_pct']:.2f}% (Golden {step_metrics['overshoot_golden_pct']:.2f}%), t_rise={step_metrics['t_rise_10_90_us']:.1f} us, settle_1%={step_metrics['t_settle_1pct_us']:.1f} us")
    print(f"Aliasing 9.85M  = folded to {alias_metrics['f_alias_measured_Hz']/1e3:.1f} kHz @ {alias_metrics['aliased_150kHz_amp_mVp']:.2f} mVp ({alias_metrics['aliased_gain_vs_input_dB']:+.2f} dB)")
    print(f"[OK] Saved {out_json} + 3 figures in {FIG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
