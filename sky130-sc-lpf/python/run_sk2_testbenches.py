#!/usr/bin/env python3
"""Generate and execute all Ngspice verification testbenches for 2nd-order SC Sallen-Key LPF."""
from __future__ import annotations

import os
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NDIR = ROOT / "ngspice"
PDK_PATH = os.environ.get("PDKPATH", "/opt/pdk/share/pdk/sky130A")
PDK_LIB = f"{PDK_PATH}/libs.tech/combined/sky130.lib.spice"

SCHROEDER_EXPR = (
    "0.9 + 0.008*sin(6.283185307179586*39062.5*time+0.26) + 0.008*sin(6.283185307179586*78125.0*time+1.43) +\n"
    "+ 0.008*sin(6.283185307179586*117187.5*time+2.86) + 0.008*sin(6.283185307179586*156250.0*time+0.77) + 0.008*sin(6.283185307179586*195312.5*time+2.20) +\n"
    "+ 0.008*sin(6.283185307179586*234375.0*time+4.05) + 0.008*sin(6.283185307179586*312500.0*time+1.13) + 0.008*sin(6.283185307179586*468750.0*time+3.51) +\n"
    "+ 0.008*sin(6.283185307179586*781250.0*time+0.44) + 0.008*sin(6.283185307179586*1562500.0*time+2.63) + 0.008*sin(6.283185307179586*3125000.0*time+5.12)"
)


def write_testbenches() -> list[str]:
    NDIR.mkdir(parents=True, exist_ok=True)
    inc_sk2 = str(NDIR / "top_sc_lpf_sk2_xschem.spice")
    inc_1st = str(NDIR / "top_sc_lpf_xschem.spice")
    common_opts = ".options reltol=1e-3 vntol=1e-5 abstol=1e-11 method=gear"

    files: dict[str, str] = {}

    # 1. Multisine Bode
    files["tb_sk2_bode.spice"] = f"""* SK2 Testbench 1: 11-Tone Schroeder Multisine Bode (top_sc_lpf_sk2)
.lib "{PDK_LIB}" tt
.temp 27
.include "{inc_sk2}"
{common_opts}

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Bvin VIN_MS 0 V = {SCHROEDER_EXPR}

XDUT VIN_MS CLK IB VOUT_MS VDD VSS top_sc_lpf_sk2
CL VOUT_MS 0 1p

.ic v(VOUT_MS)=0.9 v(XDUT.net5)=0.9 v(XDUT.XSC_SK2.net2)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 1n 38.4u 0 2n
write tb_sk2_bode.raw v(VIN_MS) v(VOUT_MS)
wrdata tb_sk2_bode.txt v(VIN_MS) v(VOUT_MS)
quit
.endc
.end
"""

    # 2a. Coherent Single-Tone FFT (Main Xschem circuit with VA+VB dummy)
    files["tb_sk2_fft.spice"] = f"""* SK2 Testbench 2: Coherent Single-Tone FFT (58.59375 kHz, Ain=0.20 V, Full Dummy)
.lib "{PDK_LIB}" tt
.temp 27
.include "{inc_sk2}"
{common_opts}

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Vin VIN_COH 0 sin(0.9 0.20 58593.75 0 0 0)

XDUT VIN_COH CLK IB VOUT VDD VSS top_sc_lpf_sk2
CL VOUT 0 1p

.ic v(VOUT)=0.9 v(XDUT.net5)=0.9 v(XDUT.XSC_SK2.net2)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 2n 64.0u 0 2n
let va = v(XDUT.XSC_SK2.net2)
let vb = v(XDUT.net5)
write tb_sk2_fft.raw v(VIN_COH) v(VOUT) va vb
wrdata tb_sk2_fft.txt v(VIN_COH) v(VOUT)
meas tran vout_max max v(VOUT) from=12.8u to=64.0u
meas tran vout_min min v(VOUT) from=12.8u to=64.0u
meas tran vout_dc  avg v(VOUT) from=12.8u to=64.0u
let vout_pp = vout_max - vout_min
print vout_pp
quit
.endc
.end
"""

    # 2b & 2c. Dummy Switch Ablation (No Dummy & VB-Only Dummy)
    for tag, dum_spice in [
        ("nodum", "* All tg_dummy disabled"),
        ("vbdum", "XDUM_B VB PHI2_B PHI2 VDD VSS tg_dummy"),
    ]:
        files[f"tb_sk2_fft_{tag}.spice"] = f"""* SK2 Testbench 2 ({tag}): Coherent FFT Dummy Switch Comparison
.lib "{PDK_LIB}" tt
.temp 27
.include "{NDIR / 'non_overlap_clk_xschem.spice'}"
.include "{NDIR / 'tg_switch_xschem.spice'}"
.include "{NDIR / 'tg_dummy_xschem.spice'}"
.include "{NDIR / 'ota_5t_xschem.spice'}"
{common_opts}

.subckt sc_sk2_core_{tag} VIN VOUT VB PHI1 PHI1_B PHI2 PHI2_B VDD VSS
XTG1 VIN net1 PHI1 PHI1_B VDD VSS tg_switch
XCS1 net1 VSS sky130_fd_pr__cap_mim_m3_1 W=4.85 L=9.85 MF=1
XTG2 net1 net2 PHI2 PHI2_B VDD VSS tg_switch
XCA net2 VOUT sky130_fd_pr__cap_mim_m3_1 W=4.85 L=9.85 MF=10 m=10
XTG3 net2 net3 PHI1 PHI1_B VDD VSS tg_switch
XCS2 net3 VSS sky130_fd_pr__cap_mim_m3_1 W=4.85 L=9.85 MF=1
XTG4 net3 VB PHI2 PHI2_B VDD VSS tg_switch
XCB VB VSS sky130_fd_pr__cap_mim_m3_1 W=4.85 L=9.85 MF=5 m=5
{dum_spice}
.ends

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Vin VIN_COH 0 sin(0.9 0.20 58593.75 0 0 0)

XCLK CLK n1 n2 n3 n4 VDD VSS non_overlap_clk
XSC VIN_COH VOUT vb n1 n2 n3 n4 VDD VSS sc_sk2_core_{tag}
XOTA vb VOUT IB VOUT VDD VSS ota_5t
CL VOUT 0 1p

.ic v(VOUT)=0.9 v(vb)=0.9 v(XSC.net2)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 2n 64.0u 0 2n
wrdata tb_sk2_fft_{tag}.txt v(VIN_COH) v(VOUT)
quit
.endc
.end
"""

    # 3a. Two-Tone Filtering (50 kHz 0.30 Vp + 2 MHz 0.12 Vp) — 2nd-Order SK2
    files["tb_sk2_twotone.spice"] = f"""* SK2 Testbench 3: Two-Tone Interferer Rejection (50 kHz 0.30 Vp + 2 MHz 0.12 Vp)
.lib "{PDK_LIB}" tt
.temp 27
.include "{inc_sk2}"
{common_opts}

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Bvin VIN_TT 0 V = 0.9 + 0.30*sin(6.283185307179586*50000*time) + 0.12*sin(6.283185307179586*2000000*time)

XDUT VIN_TT CLK IB VOUT VDD VSS top_sc_lpf_sk2
CL VOUT 0 1p

.ic v(VOUT)=0.9 v(XDUT.net5)=0.9 v(XDUT.XSC_SK2.net2)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 1n 80.0u 0 2n
write tb_sk2_twotone.raw v(VIN_TT) v(VOUT)
wrdata tb_sk2_twotone.txt v(VIN_TT) v(VOUT)
meas tran vout_pp pp v(VOUT) from=40.0u to=80.0u
meas tran vout_dc avg v(VOUT) from=40.0u to=80.0u
quit
.endc
.end
"""

    # 3b. Two-Tone Filtering — 1st-Order Baseline for direct Ngspice comparison
    files["tb_sk2_twotone_1st.spice"] = f"""* SK2 Testbench 3b: Two-Tone Interferer Rejection on 1st-Order SC LPF (Comparison)
.lib "{PDK_LIB}" tt
.temp 27
.include "{inc_1st}"
{common_opts}

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Bvin VIN_TT 0 V = 0.9 + 0.30*sin(6.283185307179586*50000*time) + 0.12*sin(6.283185307179586*2000000*time)

XDUT VIN_TT CLK IB VOUT VDD VSS top_sc_lpf
CL VOUT 0 1p

.ic v(VOUT)=0.9 v(XDUT.net5)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 1n 80.0u 0 2n
wrdata tb_sk2_twotone_1st.txt v(VIN_TT) v(VOUT)
quit
.endc
.end
"""

    # 4. Step Response (0.70 V -> 1.10 V)
    files["tb_sk2_step.spice"] = f"""* SK2 Testbench 4: Large-Signal Step Response (0.70 V -> 1.10 V, CL=1 pF)
.lib "{PDK_LIB}" tt
.temp 27
.include "{inc_sk2}"
{common_opts}

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Vin VIN_STEP 0 pwl(0 0.70 5.0u 0.70 5.002u 1.10 20.0u 1.10)

XDUT VIN_STEP CLK IB VOUT VDD VSS top_sc_lpf_sk2
CL VOUT 0 1p

.ic v(VOUT)=0.70 v(XDUT.net5)=0.70 v(XDUT.XSC_SK2.net2)=0.70
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 1n 20.0u 0 2n
let va = v(XDUT.XSC_SK2.net2)
let vb = v(XDUT.net5)
write tb_sk2_step.raw v(VIN_STEP) va vb v(VOUT)
wrdata tb_sk2_step.txt v(VIN_STEP) v(VOUT) va vb
meas tran v_init avg v(VOUT) from=4.0u to=4.95u
meas tran v_peak max v(VOUT) from=5.0u to=20.0u
meas tran v_final avg v(VOUT) from=18.0u to=20.0u
quit
.endc
.end
"""

    # 5. Aliasing Verification (9.85 MHz near f_clk = 10 MHz -> folds to 150 kHz)
    files["tb_sk2_alias.spice"] = f"""* SK2 Testbench 5: Nyquist Sampling & Aliasing (f_in = 9.85 MHz -> f_alias = 150 kHz)
.lib "{PDK_LIB}" tt
.temp 27
.include "{inc_sk2}"
{common_opts}

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
Ib VDD IB 30u
Vin VIN_AL 0 sin(0.9 0.20 9850000 0 0 0)

XDUT VIN_AL CLK IB VOUT VDD VSS top_sc_lpf_sk2
CL VOUT 0 1p

.ic v(VOUT)=0.9 v(XDUT.net5)=0.9 v(XDUT.XSC_SK2.net2)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
tran 0.5n 40.0u 0 1n
write tb_sk2_alias.raw v(VIN_AL) v(VOUT)
wrdata tb_sk2_alias.txt v(VIN_AL) v(VOUT)
meas tran vout_pp pp v(VOUT) from=20.0u to=40.0u
quit
.endc
.end
"""

    for fname, content in files.items():
        (NDIR / fname).write_text(content)
    return list(files.keys())


def run_one(sp_name: str) -> tuple[str, float]:
    log_name = sp_name.replace(".spice", ".log")
    t0 = time.monotonic()
    res = subprocess.run(
        ["ngspice", "-b", sp_name, "-o", log_name],
        cwd=NDIR,
        capture_output=True,
        text=True,
        timeout=600,
    )
    dt = time.monotonic() - t0
    log_txt = (NDIR / log_name).read_text() if (NDIR / log_name).exists() else ""
    if res.returncode != 0 or "ngspice-47 done" not in log_txt:
        raise RuntimeError(f"Ngspice failed on {sp_name} (rc={res.returncode}):\n{log_txt[-1200:]}\n{res.stderr}")
    return sp_name, dt


def main() -> int:
    names = write_testbenches()
    print(f"Generated {len(names)} SK2 Ngspice testbenches in {NDIR}. Running in parallel...")
    t0 = time.monotonic()
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(run_one, n): n for n in names}
        for fut in as_completed(futs):
            n, dt = fut.result()
            print(f"[DONE] {n:26s} ({dt:.1f} s)", flush=True)
    print(f"All {len(names)} SK2 simulations finished in {time.monotonic() - t0:.1f} s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
