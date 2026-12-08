#!/usr/bin/env python3
"""
2nd-Order Switched-Capacitor Sallen-Key LPF Golden Model (`sky130-sc-lpf`).

Architecture (Single 5T-OTA Unity-Gain Buffer + Passive 2-Stage SC Network):
  - CS1 = 100 fF (1x 4.85x9.85 um MIM), switched between VIN (Phi1) and VA (Phi2)
  - CS2 = 100 fF (1x 4.85x9.85 um MIM), switched between VA (Phi1) and VB (Phi2)
  - CA  = 1000 fF (10x unit MIM), Butterworth feedback between VA (top) and VOUT (bot)
  - CB  = 500 fF (5x unit MIM), integrating cap between VB and VSS
  - 5T-OTA configured as unity-gain voltage follower: INP = VB, INN = VOUT

Exact 2-phase discrete-time charge conservation equations:
  Phase Phi1[n]:
    CS1 samples Vin[n]:  Q_S1 = CS1 * Vin[n]
    CS2 shares with VA while VOUT holds Vout[n-1] = VB[n-1]:
      VA_1[n] = (CA * VA[n-1] + CS2 * VB[n-1]) / (CA + CS2)
  Phase Phi2[n]:
    (CB + CS2) * VB[n] = CB * VB[n-1] + CS2 * VA_1[n]
    Vout[n] = g_buf * VB[n]   (g_buf = 1 for ideal OTA; AOL/(1+AOL) for finite gain)
    (CA + CS1) * VA[n] - CA * Vout[n] = CA * (VA_1[n] - Vout[n-1]) + CS1 * Vin[n]

Closed-form Z-domain transfer function (ideal OTA):
  H(z) = (5/363) * z^-1 / (1 - (658/363) * z^-1 + (100/121) * z^-2)

Outputs:
  - python/metrics_sk2_golden.json
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.signal import lfilter
from scipy.signal.windows import hann

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

VDD = 1.8
VCM = 0.9
F_CLK = 10.0e6
T_CLK = 1.0 / F_CLK

CS1 = 100.0e-15
CS2 = 100.0e-15
CA = 1000.0e-15
CB = 500.0e-15

R1_EQ = 1.0 / (F_CLK * CS1)   # 1.0 MOhm
R2_EQ = 1.0 / (F_CLK * CS2)   # 1.0 MOhm
FC_RC2 = 1.0 / (2.0 * math.pi * math.sqrt(R1_EQ * R2_EQ * CA * CB))  # 225.079 kHz
Q_CONT = math.sqrt(CA / CB) * math.sqrt(R1_EQ * R2_EQ) / (R1_EQ + R2_EQ)  # sqrt(2)/2 = 0.7071

# 1st-order SC Golden reference parameters (C1=100 fF, C2=800 fF)
C1_ORD1 = 100.0e-15
C2_ORD1 = 800.0e-15
ALPHA_ORD1 = C1_ORD1 / (C1_ORD1 + C2_ORD1)  # 1/9
FC_SC1 = (F_CLK / (2.0 * math.pi)) * math.acos(143.0 / 144.0)  # 187.675 kHz

KB = 1.380649e-23
TEMP_K = 300.0


def sk2_z_coefficients(
    cs1: float = CS1,
    cs2: float = CS2,
    ca: float = CA,
    cb: float = CB,
    aol_linear: float | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Return exact discrete-time (b, a) polynomial coefficients for H(z) = Vout(z)/Vin(z)."""
    g_buf = 1.0 if aol_linear is None else (aol_linear / (1.0 + aol_linear))
    k1 = ca * cs2 / (ca + cs2)
    p1 = cb + cs2
    p2 = cb + (cs2 ** 2) / (ca + cs2)
    q1 = ca + cs1
    q2 = (ca ** 2) / (ca + cs2)

    # Determinant of 2x2 Z-domain charge-conservation matrix
    # Eq1: -k1*z^-1*VA + (p1 - p2*z^-1)*VB = 0
    # Eq2: (q1 - q2*z^-1)*VA + (-ca*g_buf + (ca*g_buf - k1)*z^-1)*VB = cs1*Vin
    # Wait: simplify Eq2 coeff for VB carefully:
    # (CA+CS1)*VA - CA*g_buf*VB = CA*(VA_1 - g_buf*VB[n-1]) + CS1*Vin
    # where CA*VA_1 = q2*VA[n-1] + k1*VB[n-1]
    # => LHS coeff of VB: -CA*g_buf - (k1 - CA*g_buf)*z^-1
    d0 = p1 * q1
    d1 = -(p1 * q2 + p2 * q1 + (ca * g_buf) * k1)
    d2 = p2 * q2 + (ca * g_buf - k1) * k1
    n1 = g_buf * k1 * cs1

    b = np.array([0.0, n1 / d0], dtype=np.float64)
    a = np.array([1.0, d1 / d0, d2 / d0], dtype=np.float64)
    return b, a


def sc_sk2_difference_filter(
    v_in_samples: np.ndarray,
    v_init: float = VCM,
    aol_linear: float | None = None,
) -> np.ndarray:
    """Solve exact 2-phase SK2 SC difference equation around v_init."""
    b, a = sk2_z_coefficients(aol_linear=aol_linear)
    x = np.asarray(v_in_samples, dtype=np.float64) - v_init
    return lfilter(b, a, x) + v_init


def sc_sk2_explicit_states(
    v_in_samples: np.ndarray,
    v_init: float = VCM,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Explicitly step VA[n], VB[n], Vout[n] via physical capacitor charge conservation."""
    n_pts = len(v_in_samples)
    va, vb, vout = v_init, v_init, v_init
    qs2 = CS2 * vb
    va_out = np.empty(n_pts, dtype=np.float64)
    vb_out = np.empty(n_pts, dtype=np.float64)
    for i in range(n_pts):
        qs1 = CS1 * v_in_samples[i]
        va1 = (CA * va + qs2) / (CA + CS2)
        qs2_1 = CS2 * va1

        vb_new = (CB * vb + qs2_1) / (CB + CS2)
        vout_new = vb_new
        va_new = (CA * vout_new + CA * (va1 - vout) + qs1) / (CA + CS1)

        va, vb, vout = va_new, vb_new, vout_new
        qs2 = CS2 * vb
        va_out[i] = va
        vb_out[i] = vout
    return vb_out, va_out, vb_out


def freq_response_sk2(freqs: np.ndarray, aol_linear: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Return exact discrete-time |H(e^{jwT})| (dB) and phase (deg) for SK2."""
    b, a = sk2_z_coefficients(aol_linear=aol_linear)
    z_inv = np.exp(-1j * 2.0 * np.pi * freqs * T_CLK)
    h = (b[0] + b[1] * z_inv) / (a[0] + a[1] * z_inv + a[2] * (z_inv ** 2))
    mag_db = 20.0 * np.log10(np.abs(h))
    phase_deg = np.degrees(np.unwrap(np.angle(h)))
    return mag_db, phase_deg


def freq_response_sk2_cont(freqs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return continuous Sallen-Key RC approximation H(s) = 1 / (1 + s/w0/Q + s^2/w0^2)."""
    w = 2.0 * math.pi * freqs
    w0 = 2.0 * math.pi * FC_RC2
    s = 1j * w
    h = 1.0 / (1.0 + s / (w0 * Q_CONT) + (s / w0) ** 2)
    return 20.0 * np.log10(np.abs(h)), np.degrees(np.unwrap(np.angle(h)))


def freq_response_sc1(freqs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return 1st-order SC Golden Model H1(z) magnitude (dB) & phase (deg)."""
    z_inv = np.exp(-1j * 2.0 * np.pi * freqs * T_CLK)
    h = ALPHA_ORD1 / (1.0 - (1.0 - ALPHA_ORD1) * z_inv)
    return 20.0 * np.log10(np.abs(h)), np.degrees(np.unwrap(np.angle(h)))


def find_cutoff_hz(freqs: np.ndarray, mag_db: np.ndarray, ref_db: float = 0.0) -> float:
    target = ref_db - 10.0 * math.log10(2.0)
    rel = mag_db - target
    for i in range(len(freqs) - 1):
        if rel[i] >= 0.0 >= rel[i + 1]:
            w = (0.0 - rel[i]) / (rel[i + 1] - rel[i])
            return float(10.0 ** (math.log10(freqs[i]) + w * (math.log10(freqs[i + 1]) - math.log10(freqs[i]))))
    return float("nan")


def coherent_spectral_metrics(v_out: np.ndarray, m_sig: int, n_harmonics: int = 7) -> tuple[np.ndarray, np.ndarray, dict]:
    n_fft = len(v_out)
    v_ac = v_out - np.mean(v_out)
    win = hann(n_fft, sym=False)
    cg = np.sum(win) / n_fft
    enbw = n_fft * np.sum(win ** 2) / (np.sum(win) ** 2)

    spec = np.fft.rfft(v_ac * win)
    psd = (np.abs(spec) / (n_fft * cg)) ** 2
    psd[1:-1] *= 2.0
    bp = psd / enbw
    freqs = np.fft.rfftfreq(n_fft, d=T_CLK)

    def lobe(b0: int) -> set[int]:
        return {b for b in range(b0 - 2, b0 + 3) if 0 <= b <= n_fft // 2}

    dc_bins = {0, 1, 2}
    sig_bins = lobe(m_sig)
    p_sig = float(sum(bp[b] for b in sig_bins))

    harm_dbc = {}
    harm_all: set[int] = set()
    for k in range(2, n_harmonics + 1):
        raw = (k * m_sig) % n_fft
        folded = raw if raw <= n_fft // 2 else n_fft - raw
        hb = lobe(folded) - sig_bins - dc_bins
        pk = float(sum(bp[b] for b in hb))
        harm_dbc[f"H{k}_dBc"] = float(10.0 * math.log10(max(pk, 1e-36) / p_sig))
        harm_all |= hb

    p_harm = float(sum(bp[b] for b in harm_all))
    noise_bins = [b for b in range(3, n_fft // 2) if b not in sig_bins and b not in harm_all]
    p_noise = float(sum(bp[b] for b in noise_bins))
    p_nd = p_noise + p_harm

    spur_cands = [b for b in range(3, n_fft // 2 + 1) if b not in sig_bins]
    b_spur = max(spur_cands, key=lambda b: psd[b])
    p_spur = float(sum(bp[b] for b in range(max(3, b_spur - 1), min(n_fft // 2 + 1, b_spur + 2)) if b not in sig_bins))

    snr_db = 10.0 * math.log10(p_sig / max(p_noise, 1e-36))
    sndr_db = 10.0 * math.log10(p_sig / max(p_nd, 1e-36))
    thd_db = 10.0 * math.log10(max(p_harm, 1e-36) / p_sig)
    sfdr_db = 10.0 * math.log10(p_sig / max(p_spur, 1e-36))
    spec_dbc = 10.0 * np.log10(np.maximum(psd, 1e-36) / np.max(psd[list(sig_bins)]))

    return freqs, spec_dbc, {
        "N_fft": n_fft,
        "M_sig": m_sig,
        "f_in_Hz": m_sig * F_CLK / n_fft,
        "DC_mean_V": float(np.mean(v_out)),
        "V_out_rms_V": math.sqrt(p_sig),
        "V_out_peak_V": math.sqrt(2.0 * p_sig),
        "SNR_dB": float(snr_db),
        "SNDR_dB": float(sndr_db),
        "SFDR_dB": float(sfdr_db),
        "THD_dB": float(thd_db),
        "THD_pct": float(100.0 * (10.0 ** (thd_db / 20.0))),
        "ENOB_bits": float((sndr_db - 1.76) / 6.02),
        "harmonics_dBc": harm_dbc,
    }


def main() -> int:
    b_ideal, a_ideal = sk2_z_coefficients()
    roots = np.roots(a_ideal)
    r_pole = float(np.abs(roots[0]))
    theta_pole = float(abs(np.angle(roots[0])))
    s_mag = math.hypot(math.log(r_pole), theta_pole)
    q_discrete = s_mag / (2.0 * abs(math.log(r_pole)))

    # Cross-check explicit state simulator vs lfilter
    rng = np.random.default_rng(123)
    vin_chk = VCM + 0.25 * np.sin(2.0 * np.pi * 58593.75 * np.arange(512) * T_CLK) + 0.05 * rng.normal(size=512)
    y_lfilt = sc_sk2_difference_filter(vin_chk, v_init=VCM)
    y_expl, _, _ = sc_sk2_explicit_states(vin_chk, v_init=VCM)
    solver_diff = float(np.max(np.abs(y_lfilt - y_expl)))

    # Dense Bode evaluation
    f_dense = np.logspace(3, np.log10(5.0e6), 40000)
    mag_sk2, _ = freq_response_sk2(f_dense)
    mag_sk2_ota, _ = freq_response_sk2(f_dense, aol_linear=10.0 ** (41.62 / 20.0))
    mag_sc1, _ = freq_response_sc1(f_dense)

    fc_sk2 = find_cutoff_hz(f_dense, mag_sk2, ref_db=0.0)
    fc_sk2_ota_abs = find_cutoff_hz(f_dense, mag_sk2_ota, ref_db=0.0)
    fc_sk2_ota_rel = find_cutoff_hz(f_dense, mag_sk2_ota, ref_db=float(mag_sk2_ota[0]))

    def eval_pt(fn, f_hz: float) -> float:
        return float(fn(np.array([f_hz]))[0][0])

    g50k_sk2 = eval_pt(freq_response_sk2, 50.0e3)
    g2m_sk2 = eval_pt(freq_response_sk2, 2.0e6)
    g50k_sc1 = eval_pt(freq_response_sc1, 50.0e3)
    g2m_sc1 = eval_pt(freq_response_sc1, 2.0e6)

    g500k = eval_pt(freq_response_sk2, 500.0e3)
    g1m = eval_pt(freq_response_sk2, 1.0e6)
    g1p56m = eval_pt(freq_response_sk2, 1.5625e6)
    g400k = eval_pt(freq_response_sk2, 400.0e3)
    slope_500k_1m = (g1m - g500k) / math.log10(1.0e6 / 500.0e3)
    slope_400k_1p56m = (g1p56m - g400k) / math.log10(1.5625e6 / 400.0e3)

    # Step response (0.70 -> 1.10 V)
    n_step = 150
    y_step = sc_sk2_difference_filter(np.full(n_step, 1.10), v_init=0.70)
    overshoot_pct = 100.0 * (float(np.max(y_step)) - 1.10) / 0.40
    t_peak_us = int(np.argmax(y_step)) * 0.1
    idx10 = int(np.argmax(y_step >= 0.70 + 0.1 * 0.40))
    idx90 = int(np.argmax(y_step >= 0.70 + 0.9 * 0.40))
    out1 = np.where(np.abs(y_step - 1.10) > 0.01 * 0.40)[0]
    t_settle_1pct_us = ((int(out1[-1]) + 1) * 0.1) if len(out1) else 0.0

    # Two-tone filtering (50 kHz 0.30 Vp + 2 MHz 0.12 Vp)
    idx_tt = np.arange(800, dtype=np.float64)
    vin_tt = VCM + 0.30 * np.sin(2.0 * np.pi * 50.0e3 * idx_tt * T_CLK) + 0.12 * np.sin(2.0 * np.pi * 2.0e6 * idx_tt * T_CLK)
    y_tt_sk2 = sc_sk2_difference_filter(vin_tt, v_init=VCM)
    y_tt_sc1 = lfilter([ALPHA_ORD1], [1.0, -(1.0 - ALPHA_ORD1)], vin_tt - VCM) + VCM
    # Steady-state residual 2 MHz peak in mV
    resid_2m_sk2_mv = 0.12 * (10.0 ** (g2m_sk2 / 20.0)) * 1e3
    resid_2m_sc1_mv = 0.12 * (10.0 ** (g2m_sc1 / 20.0)) * 1e3

    # Coherent FFT baseline (N=512, M=3, Ain=0.20 V matching Ngspice, plus N=16384 M=83)
    idx_512 = np.arange(256 + 512, dtype=np.float64)
    f0_58k = (3.0 / 512.0) * F_CLK
    vin_58k = VCM + 0.20 * np.sin(2.0 * np.pi * f0_58k * idx_512 * T_CLK)
    y_58k = sc_sk2_difference_filter(vin_58k, v_init=VCM)[256:]
    _, _, fft_512 = coherent_spectral_metrics(y_58k, m_sig=3)

    idx_16k = np.arange(2048 + 16384, dtype=np.float64)
    f0_50k = (83.0 / 16384.0) * F_CLK
    vin_50k = VCM + 0.20 * np.sin(2.0 * np.pi * f0_50k * idx_16k * T_CLK)
    y_50k = sc_sk2_difference_filter(vin_50k, v_init=VCM)[2048:]
    _, _, fft_16k = coherent_spectral_metrics(y_50k, m_sig=83)

    payload = {
        "topology": "2nd-Order Passive SC Sallen-Key + Single 5T-OTA Unity Buffer",
        "specs": {
            "VDD_V": VDD,
            "VCM_V": VCM,
            "f_clk_Hz": F_CLK,
            "T_clk_s": T_CLK,
            "CS1_F": CS1,
            "CS2_F": CS2,
            "CA_F": CA,
            "CB_F": CB,
            "CA_to_CB_ratio": CA / CB,
            "total_MIM_units": int(round((CS1 + CS2 + CA + CB) / 100.0e-15)),
            "R1_eq_ohm": R1_EQ,
            "R2_eq_ohm": R2_EQ,
            "Q_continuous_Butterworth": Q_CONT,
            "Q_discrete_Z": q_discrete,
            "pole_radius_z": r_pole,
            "pole_angle_deg": math.degrees(theta_pole),
            "fc_RC2_continuous_Hz": FC_RC2,
            "fc_SC2_discrete_Hz": fc_sk2,
            "fc_SC2_with_AOL41p6dB_abs_Hz": fc_sk2_ota_abs,
            "fc_SC2_with_AOL41p6dB_rel_Hz": fc_sk2_ota_rel,
            "G_DC_with_AOL41p6dB_dB": float(mag_sk2_ota[0]),
            "explicit_vs_lfilter_max_err_V": solver_diff,
        },
        "z_transfer_function": {
            "b": b_ideal.tolist(),
            "a": a_ideal.tolist(),
            "DC_gain_linear": float(np.sum(b_ideal) / np.sum(a_ideal)),
        },
        "frequency_benchmarks": {
            "peak_gain_dB": float(np.max(mag_sk2)),
            "peaking_dB": float(max(0.0, np.max(mag_sk2))),
            "gain_50kHz_SK2_dB": g50k_sk2,
            "gain_50kHz_SC1_dB": g50k_sc1,
            "gain_2MHz_SK2_dB": g2m_sk2,
            "gain_2MHz_SC1_dB": g2m_sc1,
            "extra_2MHz_rejection_dB": g2m_sc1 - g2m_sk2,
            "slope_500k_to_1M_dB_per_dec": slope_500k_1m,
            "slope_400k_to_1p56M_dB_per_dec": slope_400k_1p56m,
        },
        "step_response_0p7_to_1p1V": {
            "overshoot_pct": overshoot_pct,
            "peak_V": float(np.max(y_step)),
            "t_peak_us": t_peak_us,
            "t_rise_10_90_us": (idx90 - idx10) * 0.1,
            "t_settle_1pct_us": t_settle_1pct_us,
        },
        "twotone_50k_plus_2M": {
            "residual_2MHz_peak_SK2_mV": resid_2m_sk2_mv,
            "residual_2MHz_peak_SC1_mV": resid_2m_sc1_mv,
            "steady_vpp_SK2_V": float(np.max(y_tt_sk2[400:]) - np.min(y_tt_sk2[400:])),
            "steady_vpp_SC1_V": float(np.max(y_tt_sc1[400:]) - np.min(y_tt_sc1[400:])),
        },
        "coherent_fft_512_58kHz": fft_512,
        "coherent_fft_16384_50kHz": fft_16k,
    }

    out_path = ROOT / "python" / "metrics_sk2_golden.json"
    out_path.write_text(json.dumps(payload, indent=2))

    print("=== 2ND-ORDER SC SALLEN-KEY GOLDEN MODEL ===")
    print(f"fc_RC2 (cont) = {FC_RC2/1e3:.3f} kHz | fc_SC2 (exact Z) = {fc_sk2/1e3:.3f} kHz | Peaking = {max(0.0, np.max(mag_sk2)):.5f} dB")
    print(f"Q_cont = {Q_CONT:.4f} | Q_discrete = {q_discrete:.4f} (|z_p| = {r_pole:.5f} = 10/11)")
    print(f"50 kHz gain: {g50k_sk2:+.4f} dB (vs 1st-order {g50k_sc1:+.4f} dB)")
    print(f"2 MHz  gain: {g2m_sk2:+.3f} dB (vs 1st-order {g2m_sc1:+.3f} dB -> {g2m_sc1 - g2m_sk2:+.2f} dB extra rejection!)")
    print(f"Slope (500k->1M): {slope_500k_1m:.2f} dB/dec | (400k->1.56M): {slope_400k_1p56m:.2f} dB/dec")
    print(f"Step (0.7->1.1 V): overshoot = {overshoot_pct:.2f}%, rise = {(idx90-idx10)*0.1:.1f} us, 1% settle = {t_settle_1pct_us:.1f} us")
    print(f"Solver check (lfilter vs explicit charge): max diff = {solver_diff:.2e} V")
    print(f"[OK] Saved {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
