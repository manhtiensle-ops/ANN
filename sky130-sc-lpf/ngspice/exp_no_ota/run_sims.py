#!/usr/bin/env python3
"""Generate and run all 15 Ngspice control-experiment netlists (Cases A-E x Bode/58.59kHz/150kHz)."""
from __future__ import annotations

import os
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parent
ROOT_DIR = EXP_DIR.parents[1]
PDK_LIB = os.environ.get("PDKPATH", "/opt/pdk/share/pdk/sky130A") + "/libs.tech/combined/sky130.lib.spice"
SUBCKT_INC = str(EXP_DIR / "top_sc_lpf_no_ota.spice")

SCHROEDER_EXPR = (
    "0.9 + 0.008*sin(6.283185307179586*39062.5*time+0.26) + 0.008*sin(6.283185307179586*78125.0*time+1.43) +\n"
    "+ 0.008*sin(6.283185307179586*117187.5*time+2.86) + 0.008*sin(6.283185307179586*156250.0*time+0.77) + 0.008*sin(6.283185307179586*195312.5*time+2.20) +\n"
    "+ 0.008*sin(6.283185307179586*234375.0*time+4.05) + 0.008*sin(6.283185307179586*312500.0*time+1.13) + 0.008*sin(6.283185307179586*468750.0*time+3.51) +\n"
    "+ 0.008*sin(6.283185307179586*781250.0*time+0.44) + 0.008*sin(6.283185307179586*1562500.0*time+2.63) + 0.008*sin(6.283185307179586*3125000.0*time+5.12)"
)

CASES = {
    "caseA": {
        "desc": "Case A: With 5T-OTA, CL = 1 pF (Project Baseline)",
        "has_ota": True,
        "load_spice": "CL VOUT 0 1p",
    },
    "caseB": {
        "desc": "Case B: No 5T-OTA, CL = 0 (Open-Circuit Unloaded Trap)",
        "has_ota": False,
        "load_spice": "* No external CL or RL (open circuit)",
    },
    "caseC": {
        "desc": "Case C: No 5T-OTA, CL = 1 pF (Standard Load)",
        "has_ota": False,
        "load_spice": "CL VOUT 0 1p",
    },
    "caseD": {
        "desc": "Case D: No 5T-OTA, CL = 5 pF (Pad + Probe Capacitance)",
        "has_ota": False,
        "load_spice": "CL VOUT 0 5p",
    },
    "caseE": {
        "desc": "Case E: No 5T-OTA, CL = 1 pF || RL = 100 kOhm to VCM (0.9 V)",
        "has_ota": False,
        "load_spice": "Vcm_load VCM_REF 0 0.9\nCL VOUT 0 1p\nRL VOUT VCM_REF 100k",
    },
}


def build_netlist(case_id: str, sim_type: str) -> tuple[Path, Path, Path]:
    cfg = CASES[case_id]
    stem = f"tb_{sim_type}_{case_id}"
    sp_path = EXP_DIR / f"{stem}.spice"
    log_path = EXP_DIR / f"{stem}.log"
    txt_path = EXP_DIR / f"{stem}.txt"

    if cfg["has_ota"]:
        dut_lines = (
            "Ib VDD IB 30u\n"
            "XDUT VIN CLK IB VOUT VDD VSS top_sc_lpf\n"
        )
        ic_line = ".ic v(VOUT)=0.9 v(XDUT.net5)=0.9"
        wr_vars = "v(VIN) v(VOUT) v(XDUT.net5)"
    else:
        dut_lines = "XDUT VIN CLK VOUT VDD VSS top_sc_lpf_no_ota\n"
        ic_line = ".ic v(VOUT)=0.9"
        wr_vars = "v(VIN) v(VOUT)"

    if sim_type == "bode":
        title = f"* Experiment Bode (11-tone Schroeder) — {cfg['desc']}"
        vin_block = f"Bvin VIN 0 V = {SCHROEDER_EXPR}"
        tran_cmd = "tran 1n 51.2u 0 2n"
        meas_block = ""
    elif sim_type == "tran58k":
        title = f"* Experiment Transient (58.59375 kHz, Ain=0.20 V) — {cfg['desc']}"
        vin_block = "Vin VIN 0 sin(0.9 0.20 58593.75 0 0 0)"
        tran_cmd = "tran 2n 76.8u 0 2n"
        meas_block = (
            "meas tran vout_max max v(VOUT) from=42.667u to=76.8u\n"
            "meas tran vout_min min v(VOUT) from=42.667u to=76.8u\n"
            "meas tran vout_dc  avg v(VOUT) from=42.667u to=76.8u\n"
            "let vout_pp = vout_max - vout_min\n"
            "print vout_pp\n"
        )
    elif sim_type == "tran150k":
        title = f"* Experiment Transient (150 kHz, Ain=0.20 V) — {cfg['desc']}"
        vin_block = "Vin VIN 0 sin(0.9 0.20 150000 0 0 0)"
        tran_cmd = "tran 2n 60.0u 0 2n"
        meas_block = (
            "meas tran vout_max max v(VOUT) from=40.0u to=60.0u\n"
            "meas tran vout_min min v(VOUT) from=40.0u to=60.0u\n"
            "meas tran vout_dc  avg v(VOUT) from=40.0u to=60.0u\n"
            "let vout_pp = vout_max - vout_min\n"
            "print vout_pp\n"
        )
    else:
        raise ValueError(sim_type)

    content = f"""{title}
.lib "{PDK_LIB}" tt
.temp 27
.include "{SUBCKT_INC}"
.options reltol=1e-3 vntol=1e-5 abstol=1e-11 method=gear

Vdd VDD 0 1.8
Vss VSS 0 0.0
Vclk CLK 0 pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)
{vin_block}

{dut_lines}{cfg['load_spice']}

{ic_line}

.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=1
{tran_cmd}
wrdata {txt_path.name} {wr_vars}
{meas_block}quit
.endc
.end
"""
    sp_path.write_text(content)
    return sp_path, log_path, txt_path


def run_one(job: tuple[str, str]) -> tuple[str, float, int]:
    sp_name, log_name = job
    t0 = time.monotonic()
    res = subprocess.run(
        ["ngspice", "-b", sp_name, "-o", log_name],
        cwd=EXP_DIR,
        capture_output=True,
        text=True,
        timeout=900,
    )
    dt = time.monotonic() - t0
    log_txt = Path(EXP_DIR / log_name).read_text() if (EXP_DIR / log_name).exists() else ""
    if res.returncode != 0 or "ngspice-47 done" not in log_txt:
        raise RuntimeError(f"Ngspice failed for {sp_name} (rc={res.returncode}):\n{log_txt[-1200:]}\n{res.stderr}")
    return sp_name, dt, res.returncode


def main() -> int:
    jobs = []
    for sim_type in ("bode", "tran58k", "tran150k"):
        for case_id in CASES:
            sp_path, log_path, _ = build_netlist(case_id, sim_type)
            jobs.append((sp_path.name, log_path.name))

    print(f"Generated {len(jobs)} netlists in {EXP_DIR}. Launching up to 8 concurrent Ngspice jobs...")
    t_start = time.monotonic()
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(run_one, j): j for j in jobs}
        for fut in as_completed(futs):
            sp_name, dt, _ = fut.result()
            print(f"[DONE] {sp_name:24s} ({dt:.1f} s)", flush=True)
    print(f"All {len(jobs)} simulations completed in {time.monotonic() - t_start:.1f} s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
