#!/usr/bin/env python3
"""
Generate 7 complete, ERC-clean, directly simulatable Xschem testbench schematics
(`xschem/tb_*.sch`) covering 100% of blocks and leaf cells in `sky130-sc-lpf`:
  1. tb_logic_cells.sch    (inv_cell, nand2_cell, and2_cell)
  2. tb_non_overlap_clk.sch (Block 1: non_overlap_clk)
  3. tb_tg_switch.sch      (Block 2: tg_switch vs. NMOS/PMOS reference)
  4. tb_sc_core.sch        (Block 3: sc_core charge sharing + XDUM2)
  5. tb_ota_5t.sch         (Block 4: ota_5t .op + open-loop .ac + step .tran)
  6. tb_top_sc_lpf.sch     (Top-level coherent single-tone FFT)
  7. tb_top_bode.sch       (Top-level 11-tone Schroeder multisine Bode)

Each schematic includes `sky130_fd_pr/corner.sym` and `devices/code_shown.sym`
so it can be netlisted & simulated directly from Xschem GUI or CLI (`xschem -n -s`).
"""
from __future__ import annotations

import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from build_xschem_schematics import NDIR, ROOT, XDIR, SchBuilder, _render_sch_to_pil

SCHROEDER_TONES = [
    (39062.5, 0.26),
    (78125.0, 1.43),
    (117187.5, 2.86),
    (156250.0, 0.77),
    (195312.5, 2.20),
    (234375.0, 4.05),
    (312500.0, 1.13),
    (468750.0, 3.51),
    (781250.0, 0.44),
    (1562500.0, 2.63),
    (3125000.0, 5.12),
]

TESTBENCH_NAMES = [
    "tb_logic_cells",
    "tb_non_overlap_clk",
    "tb_tg_switch",
    "tb_sc_core",
    "tb_ota_5t",
    "tb_top_sc_lpf",
    "tb_top_bode",
]


def _escape_xschem_val(text: str) -> str:
    """Format multi-line SPICE text safely inside Xschem {...} property strings."""
    return text.strip().replace('"', '\\"')


def _add_supplies(b: SchBuilder, x_vdd: float, y_vdd: float, x_vss: float, y_vss: float) -> None:
    b.inst("devices/vsource.sym", x_vdd, y_vdd, 0, 0, "name=Vdd value=1.8 savecurrent=false")
    b.inst("devices/lab_pin.sym", x_vdd, y_vdd - 30, 0, 0, "name=l_sup_vdd lab=VDD")
    b.inst("devices/gnd.sym", x_vdd, y_vdd + 30, 0, 0, "name=g_sup_vdd lab=0")

    b.inst("devices/vsource.sym", x_vss, y_vss, 0, 0, "name=Vss value=0.0 savecurrent=false")
    b.inst("devices/lab_pin.sym", x_vss, y_vss - 30, 0, 0, "name=l_sup_vss lab=VSS")
    b.inst("devices/gnd.sym", x_vss, y_vss + 30, 0, 0, "name=g_sup_vss lab=0")


def _add_corner_and_code(
    b: SchBuilder,
    x_corner: float,
    y_corner: float,
    x_code: float,
    y_code: float,
    spice_ctrl: str,
    code_name: str = "STIMULI",
) -> None:
    b.inst("sky130_fd_pr/corner.sym", x_corner, y_corner, 0, 0, "name=CORNER only_toplevel=false corner=tt")
    val = _escape_xschem_val(spice_ctrl)
    b.inst(
        "devices/code_shown.sym",
        x_code,
        y_code,
        0,
        0,
        f'name={code_name} only_toplevel=false place=end value="{val}"',
    )


# ---------------------------------------------------------------------------
# 1. tb_logic_cells.sch (inv_cell, nand2_cell, and2_cell)
# ---------------------------------------------------------------------------
def build_tb_logic_cells() -> None:
    b = SchBuilder()
    b.frame(-560, -340, 1210, 360)
    b.title("TB0: Digital Leaf Cells Verification (inv_cell, nand2_cell, and2_cell)", -530, -308, 0.34)
    b.note("VDD = 1.8 V, VSS = 0 V | DC Inverter VTC + 4-State Truth Table (.tran, CL = 10 fF)", -530, -274, 0.23)

    _add_supplies(b, -470, -175, -360, -175)

    # Pulse stimuli Va (10 MHz) & Vb (5 MHz) covering (1,1), (0,1), (1,0), (0,0)
    b.inst(
        "devices/vsource.sym", -470, -20, 0, 0,
        'name=Va value="pulse(0 1.8 5n 0.2n 0.2n 49.8n 100n)" savecurrent=false',
    )
    b.inst("devices/lab_pin.sym", -470, -50, 0, 0, "name=l_va lab=IN_A")
    b.inst("devices/gnd.sym", -470, 10, 0, 0, "name=g_va lab=0")

    b.inst(
        "devices/vsource.sym", -470, 130, 0, 0,
        'name=Vb value="pulse(0 1.8 5n 0.2n 0.2n 99.8n 200n)" savecurrent=false',
    )
    b.inst("devices/lab_pin.sym", -470, 100, 0, 0, "name=l_vb lab=IN_B")
    b.inst("devices/gnd.sym", -470, 160, 0, 0, "name=g_vb lab=0")

    # DUT 1: XNOT at (-40, -135)
    b.wire(-175, -135, -108, -135)
    b.inst("devices/lab_pin.sym", -175, -135, 0, 0, "name=l_not_a lab=IN_A")
    b.inst(
        "inv_cell.sym", -40, -135, 0, 0,
        "name=XNOT WN=1.0 WP=2.5 LCH=0.15",
        [(-108, -135), (28, -135), (-40, -199), (-40, -71)],
    )
    b.inst("devices/lab_pin.sym", -40, -199, 0, 0, "name=lv_not lab=VDD")
    b.inst("devices/lab_pin.sym", -40, -71, 0, 0, "name=lg_not lab=VSS")
    b.wire(28, -135, 195, -135, "OUT_NOT")
    b.inst("devices/lab_pin.sym", 195, -135, 0, 1, "name=l_out_not lab=OUT_NOT")
    b.wire(125, -135, 125, -115)
    b.inst("devices/capa.sym", 125, -85, 0, 0, "name=CL_NOT value=10f m=1", [(125, -115), (125, -55)])
    b.inst("devices/gnd.sym", 125, -55, 0, 0, "name=g_cnot lab=0")

    # DUT 2: XNAND at (-40, 35)
    b.wire(-175, 15, -115, 15)
    b.inst("devices/lab_pin.sym", -175, 15, 0, 0, "name=l_nand_a lab=IN_A")
    b.wire(-175, 55, -115, 55)
    b.inst("devices/lab_pin.sym", -175, 55, 0, 0, "name=l_nand_b lab=IN_B")
    b.inst(
        "nand2_cell.sym", -40, 35, 0, 0,
        "name=XNAND",
        [(-115, 15), (-115, 55), (35, 35), (-40, -33), (-40, 103)],
    )
    b.inst("devices/lab_pin.sym", -40, -33, 0, 0, "name=lv_nand lab=VDD")
    b.inst("devices/lab_pin.sym", -40, 103, 0, 0, "name=lg_nand lab=VSS")
    b.wire(35, 35, 195, 35, "OUT_NAND")
    b.inst("devices/lab_pin.sym", 195, 35, 0, 1, "name=l_out_nand lab=OUT_NAND")
    b.wire(125, 35, 125, 55)
    b.inst("devices/capa.sym", 125, 85, 0, 0, "name=CL_NAND value=10f m=1", [(125, 55), (125, 115)])
    b.inst("devices/gnd.sym", 125, 115, 0, 0, "name=g_cnand lab=0")

    # DUT 3: XAND at (-40, 225)
    b.wire(-175, 205, -115, 205)
    b.inst("devices/lab_pin.sym", -175, 205, 0, 0, "name=l_and_a lab=IN_A")
    b.wire(-175, 245, -115, 245)
    b.inst("devices/lab_pin.sym", -175, 245, 0, 0, "name=l_and_b lab=IN_B")
    b.inst(
        "and2_cell.sym", -40, 225, 0, 0,
        "name=XAND",
        [(-115, 205), (-115, 245), (35, 225), (-40, 157), (-40, 293)],
    )
    b.inst("devices/lab_pin.sym", -40, 157, 0, 0, "name=lv_and lab=VDD")
    b.inst("devices/lab_pin.sym", -40, 293, 0, 0, "name=lg_and lab=VSS")
    b.wire(35, 225, 195, 225, "OUT_AND")
    b.inst("devices/lab_pin.sym", 195, 225, 0, 1, "name=l_out_and lab=OUT_AND")
    b.wire(125, 225, 125, 245)
    b.inst("devices/capa.sym", 125, 275, 0, 0, "name=CL_AND value=10f m=1", [(125, 245), (125, 305)])
    b.inst("devices/gnd.sym", 125, 305, 0, 0, "name=g_cand lab=0")

    ctrl = """
.temp 27
.control
set ngbehavior=hsa
set ng_nomodcheck
dc Va 0 1.8 0.01
meas dc vm_inv when v(OUT_NOT)=0.9
tran 20p 220n
write tb_logic_cells_xschem.raw
+ v(IN_A) v(IN_B) v(OUT_NOT) v(OUT_NAND) v(OUT_AND)
meas tran not_a1 find v(OUT_NOT) at=30n
meas tran not_a0 find v(OUT_NOT) at=80n
meas tran nand_11 find v(OUT_NAND) at=30n
meas tran nand_01 find v(OUT_NAND) at=80n
meas tran nand_10 find v(OUT_NAND) at=130n
meas tran nand_00 find v(OUT_NAND) at=180n
meas tran and_11 find v(OUT_AND) at=30n
meas tran and_01 find v(OUT_AND) at=80n
meas tran and_10 find v(OUT_AND) at=130n
meas tran and_00 find v(OUT_AND) at=180n
.endc
"""
    _add_corner_and_code(b, 380, -230, 380, -90, ctrl)
    (XDIR / "tb_logic_cells.sch").write_text(b.render())


# ---------------------------------------------------------------------------
# 2. tb_non_overlap_clk.sch (Block 1: non_overlap_clk)
# ---------------------------------------------------------------------------
def build_tb_non_overlap_clk() -> None:
    b = SchBuilder()
    b.frame(-520, -270, 1180, 330)
    b.title("TB1: 10 MHz Non-Overlapping Clock Generator (non_overlap_clk)", -490, -238, 0.34)
    b.note("CL = 25 fF per phase -> Target: t_nov in [2, 5] ns, overlap < 0.05 V^2 (.tran 10p 250n)", -490, -204, 0.23)

    _add_supplies(b, -440, -105, -330, -105)

    b.inst(
        "devices/vsource.sym", -430, 30, 0, 0,
        'name=Vclk value="pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)" savecurrent=false',
    )
    b.inst("devices/gnd.sym", -430, 60, 0, 0, "name=g_clk lab=0")
    b.wire(-430, 0, -185, 0, "CLK")
    b.inst("devices/lab_pin.sym", -260, 0, 0, 0, "name=l_clk_in lab=CLK")

    b.inst(
        "non_overlap_clk.sym", -50, 0, 0, 0,
        "name=XCLK",
        [(-185, 0), (85, -45), (85, -15), (85, 15), (85, 45), (-50, -105), (-50, 105)],
    )
    b.inst("devices/lab_pin.sym", -50, -105, 0, 0, "name=lv_clk lab=VDD")
    b.inst("devices/lab_pin.sym", -50, 105, 0, 0, "name=lg_clk lab=VSS")

    # Fan out 4 phases cleanly with zero crossings: PHI1/PHI1_B up, PHI2/PHI2_B down
    b.wire(85, -45, 140, -45)
    b.wire(140, -145, 140, -45)
    b.wire(140, -145, 220, -145, "PHI1")
    b.inst("devices/lab_pin.sym", 220, -145, 0, 1, "name=lo_p1 lab=PHI1")
    b.inst("devices/capa.sym", 180, -115, 0, 0, "name=CL1 value=25f m=1", [(180, -145), (180, -85)])
    b.inst("devices/gnd.sym", 180, -85, 0, 0, "name=gc1 lab=0")

    b.wire(85, -15, 275, -15)
    b.wire(275, -145, 275, -15)
    b.wire(275, -145, 355, -145, "PHI1_B")
    b.inst("devices/lab_pin.sym", 355, -145, 0, 1, "name=lo_p1b lab=PHI1_B")
    b.inst("devices/capa.sym", 315, -115, 0, 0, "name=CL1B value=25f m=1", [(315, -145), (315, -85)])
    b.inst("devices/gnd.sym", 315, -85, 0, 0, "name=gc1b lab=0")

    b.wire(85, 15, 275, 15)
    b.wire(275, 15, 275, 85)
    b.wire(275, 85, 355, 85, "PHI2")
    b.inst("devices/lab_pin.sym", 355, 85, 0, 1, "name=lo_p2 lab=PHI2")
    b.wire(315, 85, 315, 95)
    b.inst("devices/capa.sym", 315, 125, 0, 0, "name=CL2 value=25f m=1", [(315, 95), (315, 155)])
    b.inst("devices/gnd.sym", 315, 155, 0, 0, "name=gc2 lab=0")

    b.wire(85, 45, 140, 45)
    b.wire(140, 45, 140, 85)
    b.wire(140, 85, 220, 85, "PHI2_B")
    b.inst("devices/lab_pin.sym", 220, 85, 0, 1, "name=lo_p2b lab=PHI2_B")
    b.wire(180, 85, 180, 95)
    b.inst("devices/capa.sym", 180, 125, 0, 0, "name=CL2B value=25f m=1", [(180, 95), (180, 155)])
    b.inst("devices/gnd.sym", 180, 155, 0, 0, "name=gc2b lab=0")

    ctrl = """
.temp 27
.control
set ngbehavior=hsa
set ng_nomodcheck
tran 10p 250n
write tb_non_overlap_clk_xschem.raw
+ v(CLK) v(PHI1) v(PHI1_B) v(PHI2) v(PHI2_B)
meas tran t_nov_12 trig v(PHI1) val=0.9 td=45n fall=1
+ targ v(PHI2) val=0.9 td=45n rise=1
meas tran t_nov_21 trig v(PHI2) val=0.9 td=95n fall=1
+ targ v(PHI1) val=0.9 td=95n rise=1
meas tran tr_phi1 trig v(PHI1) val=0.18 td=95n rise=1
+ targ v(PHI1) val=1.62 td=95n rise=1
meas tran tf_phi1 trig v(PHI1) val=1.62 td=45n fall=1
+ targ v(PHI1) val=0.18 td=45n fall=1
let overlap_v = v(PHI1) * v(PHI2)
meas tran max_overlap_v2 max overlap_v from=40n to=220n
.endc
"""
    _add_corner_and_code(b, 470, -185, 470, -50, ctrl)
    (XDIR / "tb_non_overlap_clk.sch").write_text(b.render())


# ---------------------------------------------------------------------------
# 3. tb_tg_switch.sch (Block 2: tg_switch vs. NMOS-only & PMOS-only)
# ---------------------------------------------------------------------------
def build_tb_tg_switch() -> None:
    b = SchBuilder()
    b.frame(-560, -340, 1210, 360)
    b.title("TB2: CMOS Transmission Gate On-Resistance Sweep (tg_switch)", -530, -308, 0.34)
    b.note("DC Sweep Vin = 0 -> 1.8 V, dVds = 1 mV | Target: Ron < 5.0 kOhm across rail", -530, -274, 0.23)

    _add_supplies(b, -470, -180, -370, -180)

    b.inst("devices/vsource.sym", -470, -40, 0, 0, "name=Vphi value=1.8 savecurrent=false")
    b.inst("devices/lab_pin.sym", -470, -70, 0, 0, "name=l_vphi lab=PHI")
    b.inst("devices/gnd.sym", -470, -10, 0, 0, "name=g_vphi lab=0")

    b.inst("devices/vsource.sym", -370, -40, 0, 0, "name=Vphb value=0.0 savecurrent=false")
    b.inst("devices/lab_pin.sym", -370, -70, 0, 0, "name=l_vphb lab=PHI_B")
    b.inst("devices/gnd.sym", -370, -10, 0, 0, "name=g_vphb lab=0")

    b.inst("devices/vsource.sym", -470, 110, 0, 0, "name=Vin value=0.0 savecurrent=false")
    b.inst("devices/lab_pin.sym", -470, 80, 0, 0, "name=l_vin lab=VIN")
    b.inst("devices/gnd.sym", -470, 140, 0, 0, "name=g_vin lab=0")

    # Branch 1: Main CMOS TG DUT at (-50, -135)
    b.wire(-195, -135, -138, -135)
    b.inst("devices/lab_pin.sym", -195, -135, 0, 0, "name=l_tg_in lab=VIN")
    b.inst(
        "tg_switch.sym", -50, -135, 0, 0,
        "name=XTG",
        [(-138, -135), (38, -135), (-82, -203), (-18, -203), (-82, -67), (-18, -67)],
    )
    b.inst("devices/lab_pin.sym", -82, -203, 0, 0, "name=l_tg_pb lab=PHI_B")
    b.inst("devices/lab_pin.sym", -18, -203, 0, 1, "name=l_tg_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", -82, -67, 0, 0, "name=l_tg_p lab=PHI")
    b.inst("devices/lab_pin.sym", -18, -67, 0, 1, "name=l_tg_vss lab=VSS")
    b.wire(38, -135, 165, -135, "VOUT")
    b.inst("devices/lab_pin.sym", 115, -135, 0, 0, "name=l_vout_tg lab=VOUT")
    b.inst("devices/vsource.sym", 165, -105, 0, 0, "name=Vtst value=1m savecurrent=false")
    b.inst("devices/lab_pin.sym", 165, -75, 0, 1, "name=l_vtst_m lab=VIN")

    # Branch 2: NMOS-only reference at (-30, 55) (D=top(-10,25), S=bot(-10,85), G=(-50,55), B=(-10,55))
    b.inst(
        "sky130_fd_pr/nfet_01v8.sym", -30, 55, 0, 0,
        "name=MN_ONLY model=nfet_01v8 W=2.0 L=0.15 nf=1 mult=1",
        [(-10, 25), (-50, 55), (-10, 85), (-10, 55)],
    )
    b.wire(-120, 55, -50, 55)
    b.inst("devices/lab_pin.sym", -120, 55, 0, 0, "name=l_mn_g lab=PHI")
    b.wire(-120, 85, -10, 85)
    b.inst("devices/lab_pin.sym", -120, 85, 0, 0, "name=l_mn_s lab=VIN")
    b.wire(-10, 55, 35, 55)
    b.inst("devices/lab_pin.sym", 35, 55, 0, 1, "name=l_mn_b lab=VSS")
    b.wire(-10, 25, 165, 25, "VOUT_N")
    b.inst("devices/lab_pin.sym", 115, 25, 0, 0, "name=l_vout_n lab=VOUT_N")
    b.inst("devices/vsource.sym", 165, 55, 0, 0, "name=Vtn value=1m savecurrent=false")
    b.inst("devices/lab_pin.sym", 165, 85, 0, 1, "name=l_vtn_m lab=VIN")

    # Branch 3: PMOS-only reference at (-30, 210) (S=top(-10,180), D=bot(-10,240), G=(-50,210), B=(-10,210))
    b.inst(
        "sky130_fd_pr/pfet_01v8.sym", -30, 210, 0, 0,
        "name=MP_ONLY model=pfet_01v8 W=6.0 L=0.15 nf=2 mult=1",
        [(-10, 180), (-50, 210), (-10, 240), (-10, 210)],
    )
    b.wire(-120, 180, -10, 180)
    b.inst("devices/lab_pin.sym", -120, 180, 0, 0, "name=l_mp_s lab=VIN")
    b.wire(-120, 210, -50, 210)
    b.inst("devices/lab_pin.sym", -120, 210, 0, 0, "name=l_mp_g lab=PHI_B")
    b.wire(-10, 210, 35, 210)
    b.inst("devices/lab_pin.sym", 35, 210, 0, 1, "name=l_mp_b lab=VDD")
    b.wire(-10, 240, 165, 240, "VOUT_P")
    b.inst("devices/lab_pin.sym", 115, 240, 0, 0, "name=l_vout_p lab=VOUT_P")
    b.inst("devices/vsource.sym", 165, 270, 0, 0, "name=Vtp value=1m savecurrent=false")
    b.inst("devices/lab_pin.sym", 165, 300, 0, 1, "name=l_vtp_m lab=VIN")

    ctrl = """
.temp 27
.control
set ngbehavior=hsa
set ng_nomodcheck
dc Vin 0 1.8 0.005
let ron_tg_kohm = (1m / abs(i(Vtst))) / 1e3
let ron_n_kohm = (1m / max(abs(i(Vtn)), 1e-12)) / 1e3
let ron_p_kohm = (1m / max(abs(i(Vtp)), 1e-12)) / 1e3
write tb_tg_switch_xschem.raw
+ ron_tg_kohm ron_n_kohm ron_p_kohm
meas dc ron_at_vcm_kohm find ron_tg_kohm at=0.9
meas dc ron_max_sig_kohm max ron_tg_kohm from=0.5 to=1.3
meas dc ron_max_rail_kohm max ron_tg_kohm from=0.0 to=1.8
meas dc ron_min_rail_kohm min ron_tg_kohm from=0.0 to=1.8
.endc
"""
    _add_corner_and_code(b, 350, -230, 350, -90, ctrl)
    (XDIR / "tb_tg_switch.sch").write_text(b.render())


# ---------------------------------------------------------------------------
# 4. tb_sc_core.sch (Block 3: sc_core charge sharing + XDUM2)
# ---------------------------------------------------------------------------
def build_tb_sc_core() -> None:
    b = SchBuilder()
    b.frame(-560, -320, 1180, 310)
    b.title("TB3: Switched-Capacitor Core Charge-Sharing Verification (sc_core)", -530, -288, 0.34)
    b.note("Ideal 10 MHz non-overlapping clocks (t_nov = 3 ns) + 0.5 -> 1.3 V step -> C1:C2 = 1:8", -530, -254, 0.23)

    _add_supplies(b, -470, -160, -360, -160)

    b.inst(
        "devices/vsource.sym", -470, -35, 0, 0,
        'name=Vin value="pulse(0.5 1.3 200n 0.5n 0.5n 6u 12u)" savecurrent=false',
    )
    b.inst("devices/lab_pin.sym", -470, -65, 0, 0, "name=l_sc_vin lab=VIN")
    b.inst("devices/gnd.sym", -470, -5, 0, 0, "name=g_sc_vin lab=0")

    # 4 non-overlapping phase stimulus sources
    clocks = [
        ("Vphi1", "PHI1", -470, 95, "pulse(0 1.8 3n 0.2n 0.2n 46.8n 100n)"),
        ("Vphi1b", "PHI1_B", -470, 220, "pulse(1.8 0 3n 0.2n 0.2n 46.8n 100n)"),
        ("Vphi2", "PHI2", -170, 95, "pulse(0 1.8 53n 0.2n 0.2n 46.8n 100n)"),
        ("Vphi2b", "PHI2_B", -170, 220, "pulse(1.8 0 53n 0.2n 0.2n 46.8n 100n)"),
    ]
    for vname, lname, vx, vy, pval in clocks:
        b.inst("devices/vsource.sym", vx, vy, 0, 0, f'name={vname} value="{pval}" savecurrent=false')
        b.inst("devices/lab_pin.sym", vx, vy - 30, 0, 0, f"name=l_{lname.lower()} lab={lname}")
        b.inst("devices/gnd.sym", vx, vy + 30, 0, 0, f"name=g_{lname.lower()} lab=0")

    # DUT: XSC at (150, -75) -> left pins at x=25, right VX at x=275
    b.inst(
        "sc_core.sym", 150, -75, 0, 0,
        "name=XSC",
        [(25, -110), (275, -110), (25, -80), (25, -57), (25, -34), (25, -11), (150, -190), (150, 40)],
    )
    for idx, (pname, py) in enumerate([("VIN", -110), ("PHI1", -80), ("PHI1_B", -57), ("PHI2", -34), ("PHI2_B", -11)]):
        b.wire(-30, py, 25, py)
        b.inst("devices/lab_pin.sym", -30, py, 0, 0, f"name=l_xsc_{idx} lab={pname}")
    b.inst("devices/lab_pin.sym", 150, -190, 0, 0, "name=lv_sc lab=VDD")
    b.inst("devices/lab_pin.sym", 150, 40, 0, 0, "name=lg_sc lab=VSS")

    b.wire(275, -110, 345, -110, "VX")
    b.inst("devices/lab_pin.sym", 345, -110, 0, 1, "name=lo_vx lab=VX")

    ctrl = """
.temp 27
.options reltol=1e-4 vntol=1e-6 abstol=1e-12 method=gear
.ic v(VX)=0.5
.control
set ngbehavior=hsa
set ng_nomodcheck
tran 0.5n 5.2u
write tb_sc_core_xschem.raw v(VIN) v(PHI1) v(PHI2) v(VX)
meas tran vx_init find v(VX) at=198n
meas tran vx_step8 find v(VX) at=998n
meas tran vx_step9 find v(VX) at=1098n
meas tran vx_final find v(VX) at=5198n
.endc
"""
    _add_corner_and_code(b, 430, -210, 430, -65, ctrl)
    (XDIR / "tb_sc_core.sch").write_text(b.render())


# ---------------------------------------------------------------------------
# 5. tb_ota_5t.sch (Block 4: Dual-DUT .op + Open-Loop .ac + Step .tran)
# ---------------------------------------------------------------------------
def build_tb_ota_5t() -> None:
    b = SchBuilder()
    b.frame(-580, -350, 1260, 440)
    b.title("TB4: 5T-OTA .op, Open-Loop .ac (Lfb=1GH, Cfb=1GF) & Unity-Gain .tran", -550, -318, 0.34)
    b.note("Targets: M1-M5 Sat | AOL > 40 dB | GBW > 10 MHz | PM >= 60 deg | CL = 1 pF", -550, -284, 0.23)

    _add_supplies(b, -500, -180, -400, -180)
    b.inst("devices/vsource.sym", -300, -180, 0, 0, "name=Vcm value=0.9 savecurrent=false")
    b.inst("devices/lab_pin.sym", -300, -210, 0, 0, "name=l_vcm lab=VCM")
    b.inst("devices/gnd.sym", -300, -150, 0, 0, "name=g_vcm lab=0")

    # DUT 1: XOTA_AC at (40, -110)
    b.inst("devices/isource.sym", -190, -100, 0, 0, "name=Ib1 value=30u")
    b.inst("devices/lab_pin.sym", -190, -130, 0, 0, "name=l_ib1_vdd lab=VDD")
    b.wire(-190, -70, -190, -65)
    b.wire(-190, -65, -75, -65, "IB1")
    b.inst("devices/lab_pin.sym", -190, -65, 0, 0, "name=l_ib1_net lab=IB1")

    b.inst("devices/vsource.sym", -290, -45, 0, 0, 'name=Vac value="dc 0 ac 1" savecurrent=false')
    b.wire(-290, -140, -290, -75)
    b.wire(-290, -140, -75, -140, "INP1")
    b.inst("devices/lab_pin.sym", -135, -140, 0, 0, "name=l_inp1_net lab=INP1")
    b.inst("devices/lab_pin.sym", -290, -15, 0, 0, "name=l_vac_vcm lab=VCM")

    b.inst(
        "ota_5t.sym", 40, -110, 0, 0,
        "name=XOTA_AC",
        [(-75, -140), (-75, -100), (-75, -65), (155, -120), (40, -210), (40, -10)],
    )
    b.inst("devices/lab_pin.sym", 40, -210, 0, 0, "name=lv_ac lab=VDD")
    b.inst("devices/lab_pin.sym", 40, -10, 0, 0, "name=lg_ac lab=VSS")

    b.wire(155, -120, 260, -120, "VOUT_AC")
    b.inst("devices/lab_pin.sym", 260, -120, 0, 1, "name=lo_vac lab=VOUT_AC")
    b.wire(260, -120, 260, -105)
    b.inst("devices/capa.sym", 260, -75, 0, 0, "name=CL1 value=1p m=1", [(260, -105), (260, -45)])
    b.inst("devices/gnd.sym", 260, -45, 0, 0, "name=g_cl1 lab=0")

    # Ultra-low-cutoff DC feedback loop: Lfb = 1 GH, Cfb = 1 GF
    b.wire(205, -120, 205, 40)
    b.wire(70, 40, 205, 40)
    b.inst("devices/ind.sym", 40, 40, 1, 0, "name=Lfb value=1G m=1", [(70, 40), (10, 40)])
    b.wire(-115, 40, 10, 40)
    b.wire(-115, -100, -115, 40)
    b.wire(-115, -100, -75, -100, "INN1")
    b.inst("devices/lab_pin.sym", -115, 25, 0, 1, "name=l_inn1_net lab=INN1")
    b.wire(-115, 40, -115, 45)
    b.inst("devices/capa.sym", -115, 75, 0, 0, "name=Cfb value=1G m=1", [(-115, 45), (-115, 105)])
    b.inst("devices/gnd.sym", -115, 105, 0, 0, "name=g_cfb lab=0")

    # DUT 2: XOTA_TR at (40, 205) (Unity-gain closed-loop step)
    b.inst(
        "devices/vsource.sym", -290, 175, 0, 0,
        'name=Vstep value="pulse(0.70 1.10 40n 0.5n 0.5n 160n 360n)" savecurrent=false',
    )
    b.wire(-290, 145, -150, 145)
    b.wire(-150, 145, -150, 175)
    b.wire(-150, 175, -75, 175, "INP2")
    b.inst("devices/lab_pin.sym", -150, 145, 0, 0, "name=l_inp2_net lab=INP2")
    b.inst("devices/gnd.sym", -290, 205, 0, 0, "name=g_vstep lab=0")

    b.inst("devices/isource.sym", -190, 250, 0, 0, "name=Ib2 value=30u")
    b.inst("devices/lab_pin.sym", -190, 220, 0, 0, "name=l_ib2_vdd lab=VDD")
    b.wire(-190, 250, -190, 280)
    b.wire(-190, 280, -135, 280)
    b.wire(-135, 250, -135, 280)
    b.wire(-135, 250, -75, 250, "IB2")
    b.inst("devices/lab_pin.sym", -190, 280, 0, 0, "name=l_ib2_net lab=IB2")

    b.inst(
        "ota_5t.sym", 40, 205, 0, 0,
        "name=XOTA_TR",
        [(-75, 175), (-75, 215), (-75, 250), (155, 195), (40, 105), (40, 305)],
    )
    b.inst("devices/lab_pin.sym", 40, 105, 0, 0, "name=lv_tr lab=VDD")
    b.inst("devices/lab_pin.sym", 40, 305, 0, 0, "name=lg_tr lab=VSS")
    b.wire(155, 195, 260, 195, "VOUT_TR")
    b.inst("devices/lab_pin.sym", 260, 195, 0, 1, "name=lo_vtr lab=VOUT_TR")
    b.wire(260, 195, 260, 210)
    b.inst("devices/capa.sym", 260, 240, 0, 0, "name=CL2 value=1p m=1", [(260, 210), (260, 270)])
    b.inst("devices/gnd.sym", 260, 270, 0, 0, "name=g_cl2 lab=0")

    # Unity-gain feedback loop for XOTA_TR
    b.wire(205, 195, 205, 325)
    b.wire(-105, 325, 205, 325)
    b.wire(-105, 215, -105, 325)
    b.wire(-105, 215, -75, 215)

    ctrl = """
.temp 27
.control
set ngbehavior=hsa
set ng_nomodcheck
op
print v(VOUT_AC)
let m1_m = @m.xota_ac.xm1.msky130_fd_pr__nfet_01v8[vds]
+ - @m.xota_ac.xm1.msky130_fd_pr__nfet_01v8[vdsat]
let m2_m = @m.xota_ac.xm2.msky130_fd_pr__nfet_01v8[vds]
+ - @m.xota_ac.xm2.msky130_fd_pr__nfet_01v8[vdsat]
let m3_m = @m.xota_ac.xm3.msky130_fd_pr__pfet_01v8[vds]
+ - @m.xota_ac.xm3.msky130_fd_pr__pfet_01v8[vdsat]
let m4_m = @m.xota_ac.xm4.msky130_fd_pr__pfet_01v8[vds]
+ - @m.xota_ac.xm4.msky130_fd_pr__pfet_01v8[vdsat]
let m5_m = @m.xota_ac.xm5.msky130_fd_pr__nfet_01v8[vds]
+ - @m.xota_ac.xm5.msky130_fd_pr__nfet_01v8[vdsat]
print m1_m m2_m m3_m m4_m m5_m
ac dec 100 10 1G
set units=degrees
let gain_db = vdb(VOUT_AC)
let phase_deg = vp(VOUT_AC)
write tb_ota_5t_ac_xschem.raw gain_db phase_deg
meas ac aol_db find gain_db at=100
meas ac gbw_hz when gain_db=0
meas ac ph_at_gbw find phase_deg when gain_db=0
let pm_deg = 180 + ph_at_gbw
print pm_deg
tran 50p 360n
write tb_ota_5t_tran_xschem.raw v(INP2) v(VOUT_TR)
meas tran t_sr_r trig v(VOUT_TR) val=0.74 td=35n rise=1
+ targ v(VOUT_TR) val=1.06 td=35n rise=1
meas tran t_sr_f trig v(VOUT_TR) val=1.06 td=195n fall=1
+ targ v(VOUT_TR) val=0.74 td=195n fall=1
let sr_rise_v_us = 0.32 / (t_sr_r * 1e6)
let sr_fall_v_us = 0.32 / (t_sr_f * 1e6)
print sr_rise_v_us sr_fall_v_us
.endc
"""
    _add_corner_and_code(b, 385, -255, 385, -135, ctrl)
    (XDIR / "tb_ota_5t.sch").write_text(b.render())


# ---------------------------------------------------------------------------
# 6. tb_top_sc_lpf.sch (Top-Level Coherent Single-Tone FFT)
# ---------------------------------------------------------------------------
def build_tb_top_sc_lpf() -> None:
    b = SchBuilder()
    b.frame(-560, -305, 1180, 305)
    b.title("TB5: Top-Level SC-LPF Coherent Single-Tone FFT Testbench (top_sc_lpf)", -530, -273, 0.34)
    b.note("f0 = 58.59375 kHz (M=3, N=512), f_clk = 10 MHz, CL = 1 pF | 64 settling + 512 FFT clocks", -530, -239, 0.23)

    _add_supplies(b, -470, -145, -360, -145)

    b.inst(
        "devices/vsource.sym", -450, -25, 0, 0,
        'name=Vin value="sin(0.9 0.20 58593.75 0 0 0)" savecurrent=false',
    )
    b.wire(-450, -55, -185, -55)
    b.wire(-185, -55, -185, -25)
    b.wire(-185, -25, -115, -25, "VIN_COH")
    b.inst("devices/lab_pin.sym", -185, -55, 0, 1, "name=l_vin_coh lab=VIN_COH")
    b.inst("devices/gnd.sym", -450, 5, 0, 0, "name=g_vin_coh lab=0")

    b.inst(
        "devices/vsource.sym", -450, 85, 0, 0,
        'name=Vclk value="pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)" savecurrent=false',
    )
    b.wire(-450, 55, -205, 55)
    b.wire(-205, 5, -205, 55)
    b.wire(-205, 5, -115, 5, "CLK")
    b.inst("devices/lab_pin.sym", -205, 5, 0, 0, "name=l_clk_coh lab=CLK")
    b.inst("devices/gnd.sym", -450, 115, 0, 0, "name=g_clk_coh lab=0")

    b.inst("devices/isource.sym", -240, 175, 0, 0, "name=Ib value=30u")
    b.inst("devices/lab_pin.sym", -240, 145, 0, 0, "name=l_ib_vdd lab=VDD")
    b.wire(-240, 205, -165, 205)
    b.wire(-165, 35, -165, 205)
    b.wire(-165, 35, -115, 35, "IB")
    b.inst("devices/lab_pin.sym", -165, 35, 0, 0, "name=l_ib_coh lab=IB")

    b.inst(
        "top_sc_lpf.sym", 0, 0, 0, 0,
        "name=XDUT",
        [(-115, -25), (-115, 5), (-115, 35), (115, 0), (0, -93), (0, 93)],
    )
    b.inst("devices/lab_pin.sym", 0, -93, 0, 0, "name=lv_top lab=VDD")
    b.inst("devices/lab_pin.sym", 0, 93, 0, 0, "name=lg_top lab=VSS")

    b.wire(115, 0, 250, 0, "VOUT")
    b.inst("devices/lab_pin.sym", 250, 0, 0, 1, "name=lo_top lab=VOUT")
    b.wire(200, 0, 200, 15)
    b.inst("devices/capa.sym", 200, 45, 0, 0, "name=CL value=1p m=1", [(200, 15), (200, 75)])
    b.inst("devices/gnd.sym", 200, 75, 0, 0, "name=g_cl_top lab=0")

    ctrl = """
.temp 27
.options reltol=1e-3 vntol=1e-5 abstol=1e-11 method=gear
.ic v(VOUT)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
tran 2n 57.6u 0 2n
write tb_top_sc_lpf_xschem.raw v(VIN_COH) v(VOUT)
wrdata tb_top_sc_lpf_xschem.txt v(VIN_COH) v(VOUT)
meas tran vout_max max v(VOUT) from=6.4u to=57.6u
meas tran vout_min min v(VOUT) from=6.4u to=57.6u
meas tran vout_dc avg v(VOUT) from=6.4u to=57.6u
let vout_pp = vout_max - vout_min
print vout_pp
.endc
"""
    _add_corner_and_code(b, 350, -195, 350, -55, ctrl)
    (XDIR / "tb_top_sc_lpf.sch").write_text(b.render())


# ---------------------------------------------------------------------------
# 7. tb_top_bode.sch (Top-Level 11-Tone Schroeder Multisine Bode)
# ---------------------------------------------------------------------------
def build_tb_top_bode() -> None:
    b = SchBuilder()
    b.frame(-560, -335, 1280, 355)
    b.title("TB6: Top-Level SC-LPF 11-Tone Schroeder Multisine Bode Testbench", -530, -303, 0.34)
    b.note("N = 256 clocks (df = 39.0625 kHz), 64 settling clocks | Extracts discrete |H(f)| & fc", -530, -269, 0.23)

    _add_supplies(b, -470, -165, -360, -165)

    b.wire(-195, -25, -115, -25, "VIN_MS")
    b.inst("devices/lab_pin.sym", -195, -25, 0, 0, "name=l_vin_ms lab=VIN_MS")

    b.inst(
        "devices/vsource.sym", -450, 35, 0, 0,
        'name=Vclk value="pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)" savecurrent=false',
    )
    b.wire(-450, 5, -115, 5, "CLK")
    b.inst("devices/lab_pin.sym", -195, 5, 0, 0, "name=l_clk_ms lab=CLK")
    b.inst("devices/gnd.sym", -450, 65, 0, 0, "name=g_clk_ms lab=0")

    b.inst("devices/isource.sym", -240, 145, 0, 0, "name=Ib value=30u")
    b.inst("devices/lab_pin.sym", -240, 115, 0, 0, "name=l_ib_ms_vdd lab=VDD")
    b.wire(-240, 175, -165, 175)
    b.wire(-165, 35, -165, 175)
    b.wire(-165, 35, -115, 35, "IB")
    b.inst("devices/lab_pin.sym", -165, 35, 0, 0, "name=l_ib_ms lab=IB")

    b.inst(
        "top_sc_lpf.sym", 0, 0, 0, 0,
        "name=XDUT",
        [(-115, -25), (-115, 5), (-115, 35), (115, 0), (0, -93), (0, 93)],
    )
    b.inst("devices/lab_pin.sym", 0, -93, 0, 0, "name=lv_ms lab=VDD")
    b.inst("devices/lab_pin.sym", 0, 93, 0, 0, "name=lg_ms lab=VSS")

    b.wire(115, 0, 250, 0, "VOUT_MS")
    b.inst("devices/lab_pin.sym", 250, 0, 0, 1, "name=lo_ms lab=VOUT_MS")
    b.wire(200, 0, 200, 15)
    b.inst("devices/capa.sym", 200, 45, 0, 0, "name=CL value=1p m=1", [(200, 15), (200, 75)])
    b.inst("devices/gnd.sym", 200, 75, 0, 0, "name=g_cl_ms lab=0")

    tone_lines = ["0.9"]
    for freq_hz, phase_rad in SCHROEDER_TONES:
        tone_lines.append(f"+ + 0.008*sin(6.283185307179586*{freq_hz:.1f}*time+{phase_rad:.2f})")
    func_expr = _escape_xschem_val("\n".join(tone_lines))
    b.inst(
        "devices/bsource.sym",
        360,
        -150,
        0,
        0,
        f'name=Bvin VAR=V FUNC="{func_expr}" m=1',
    )
    b.inst("devices/lab_pin.sym", 360, -180, 0, 0, "name=l_bvin_ms lab=VIN_MS")
    b.inst("devices/gnd.sym", 360, -120, 0, 0, "name=g_bvin_ms lab=0")

    ctrl = """
.temp 27
.options reltol=1e-3 vntol=1e-5 abstol=1e-11 method=gear
.ic v(VOUT_MS)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=2
tran 1n 32.0u 0 2n
write tb_top_bode_xschem.raw v(VIN_MS) v(VOUT_MS)
wrdata tb_top_bode_xschem.txt v(VIN_MS) v(VOUT_MS)
.endc
"""
    _add_corner_and_code(b, 360, -245, 360, 30, ctrl)
    (XDIR / "tb_top_bode.sch").write_text(b.render())


def build_all_testbench_schematics() -> None:
    XDIR.mkdir(parents=True, exist_ok=True)
    build_tb_logic_cells()
    build_tb_non_overlap_clk()
    build_tb_tg_switch()
    build_tb_sc_core()
    build_tb_ota_5t()
    build_tb_top_sc_lpf()
    build_tb_top_bode()


def netlist_all_testbenches() -> None:
    """Netlist top-level testbenches without `--tcl set top_subckt 1` so sources & `.end` stay runnable."""
    NDIR.mkdir(parents=True, exist_ok=True)
    env = {
        **os.environ,
        "PDK_ROOT": "/foss/pdks",
        "PDK": "sky130A",
        "PDKPATH": "/foss/pdks/sky130A",
        "XSCHEM_USER_LIBRARY_PATH": str(XDIR),
    }
    rcfile = str(XDIR / "xschemrc")
    for tb in TESTBENCH_NAMES:
        sch_path = XDIR / f"{tb}.sch"
        out_spice = f"{tb}_xschem.spice"
        log_file = Path("/tmp") / f"xschem_{tb}.log"
        cmd = [
            "xschem",
            "--rcfile", rcfile,
            "-x", "-r", "-q", "-n", "-s",
            "-l", str(log_file),
            "-o", str(NDIR),
            "-N", out_spice,
            str(sch_path),
        ]
        res = subprocess.run(cmd, cwd=XDIR, env=env, capture_output=True, text=True, timeout=30)
        sp_path = NDIR / out_spice
        log_txt = log_file.read_text() if log_file.exists() else ""
        if res.returncode != 0 or not sp_path.exists() or "Error:" in log_txt:
            raise RuntimeError(f"Failed netlisting {tb}.sch:\n{log_txt}\n{res.stdout}\n{res.stderr}")
        print(f"[OK] Netlisted Xschem testbench: xschem/{tb}.sch -> ngspice/{out_spice}")


def _parse_meas(log_text: str) -> dict[str, float]:
    vals: dict[str, float] = {}
    for line in log_text.splitlines():
        m = re.match(r"^\s*([@\w.\[\]()+-]+)\s*=\s*([-+0-9.eE]+)", line)
        if m:
            vals[m.group(1).strip().lower()] = float(m.group(2))
    return vals


def run_and_verify_testbenches() -> dict:
    """Run Ngspice-47 on all 7 Xschem-netlisted testbenches and assert every quantitative gate."""
    from ngspice_vs_golden import coherent_fft_metrics, extract_multisine_bode, sample_at_times

    env = {
        **os.environ,
        "PDK_ROOT": "/foss/pdks",
        "PDK": "sky130A",
        "PDKPATH": "/foss/pdks/sky130A",
    }
    results: dict[str, dict] = {}
    for tb in TESTBENCH_NAMES:
        sp_name = f"{tb}_xschem.spice"
        log_path = NDIR / f"{tb}_xschem.log"
        res = subprocess.run(
            ["ngspice", "-b", sp_name],
            cwd=NDIR,
            env=env,
            capture_output=True,
            text=True,
            timeout=240,
        )
        full_log = res.stdout + ("\n" + res.stderr if res.stderr else "")
        log_path.write_text(full_log)
        if res.returncode != 0 or (
            "ngspice-47 done" not in full_log
            and "Simulation executed from .control section" not in full_log
        ):
            raise RuntimeError(f"Ngspice failed on {sp_name} (rc={res.returncode}):\n{full_log[-1500:]}")
        results[tb] = _parse_meas(full_log)
        print(f"[PASS] Simulated {sp_name} -> {log_path.name}")

    # 1. Logic cells truth table + inverter midpoint
    m0 = results["tb_logic_cells"]
    assert 0.80 <= m0["vm_inv"] <= 1.00, f"Unexpected vm_inv: {m0}"
    assert m0["not_a1"] < 0.05 and m0["not_a0"] > 1.75
    assert m0["nand_11"] < 0.05 and min(m0["nand_01"], m0["nand_10"], m0["nand_00"]) > 1.75
    assert m0["and_11"] > 1.75 and max(m0["and_01"], m0["and_10"], m0["and_00"]) < 0.05

    # 2. Non-overlap clock
    m1 = results["tb_non_overlap_clk"]
    assert 2.0e-9 <= m1["t_nov_12"] <= 5.0e-9, m1
    assert 2.0e-9 <= m1["t_nov_21"] <= 5.0e-9, m1
    assert m1["max_overlap_v2"] < 0.05, m1

    # 3. TG switch
    m2 = results["tb_tg_switch"]
    assert m2["ron_at_vcm_kohm"] < 5.0 and m2["ron_max_rail_kohm"] < 5.0, m2

    # 4. SC core step-response charge conservation (with standalone BSIM4 switch parasitics, alpha_eff ~ 0.120)
    m3 = results["tb_sc_core"]
    alpha_eff = 1.0 - ((1.3 - m3["vx_step8"]) / (1.3 - m3["vx_init"])) ** (1.0 / 8.0)
    v9_pred = (1.0 - alpha_eff) * m3["vx_step8"] + alpha_eff * 1.3
    assert abs(m3["vx_init"] - 0.5) < 0.005, m3
    assert 0.111 <= alpha_eff <= 0.125, f"Unexpected standalone alpha_eff={alpha_eff:.5f}: {m3}"
    assert abs(m3["vx_step9"] - v9_pred) < 0.002, (m3["vx_step9"], v9_pred)
    assert 1.295 <= m3["vx_final"] <= 1.305, m3
    m3["alpha_eff_measured"] = alpha_eff

    # 5. 5T-OTA
    m4 = results["tb_ota_5t"]
    for idx in range(1, 6):
        assert m4[f"m{idx}_m"] > 0.0, f"M{idx} not saturated: {m4}"
    assert m4["aol_db"] > 40.0 and m4["gbw_hz"] > 10.0e6 and m4["pm_deg"] >= 60.0, m4
    assert m4["sr_rise_v_us"] > 20.0 and m4["sr_fall_v_us"] > 20.0, m4

    # 6. Top-level FFT & Multisine Bode cross-check
    top_fft_data = np.loadtxt(NDIR / "tb_top_sc_lpf_xschem.txt")
    t_fft = top_fft_data[:, 0]
    vout_fft = top_fft_data[:, 3]
    t_strobe = np.arange(64, 64 + 512, dtype=float) * 100.0e-9 + 98.0e-9
    v_samples = sample_at_times(t_fft, vout_fft, t_strobe)
    _, _, fft_metrics = coherent_fft_metrics(v_samples, m_sig=3)
    assert fft_metrics["SFDR_dB"] >= 50.0, fft_metrics
    assert fft_metrics["THD_dB"] <= -46.0, fft_metrics

    top_bode_data = np.loadtxt(NDIR / "tb_top_bode_xschem.txt")
    bode_metrics = extract_multisine_bode(
        top_bode_data[:, 0], top_bode_data[:, 1], top_bode_data[:, 3], phi2_offset_s=98.0e-9
    )
    assert bode_metrics["pass_5pct_gate"], bode_metrics

    bode_metrics["pass_5pct_gate"] = bool(bode_metrics["pass_5pct_gate"])
    summary = {
        "tb_logic_cells": m0,
        "tb_non_overlap_clk": m1,
        "tb_tg_switch": m2,
        "tb_sc_core": m3,
        "tb_ota_5t": m4,
        "tb_top_sc_lpf_fft": fft_metrics,
        "tb_top_bode": bode_metrics,
    }
    out_json = ROOT / "python" / "metrics_xschem_testbenches.json"
    out_json.write_text(json.dumps(summary, indent=2, default=lambda x: x.item() if hasattr(x, "item") else str(x)))
    print(
        f"[VERIFIED] All 7 Xschem testbenches passed! "
        f"fc={bode_metrics['fc_prelayout_Hz']/1e3:.3f} kHz ({bode_metrics['fc_error_pct']:+.2f}%), "
        f"SFDR={fft_metrics['SFDR_dB']:.2f} dB, Ron_max={m2['ron_max_rail_kohm']:.3f} kOhm, "
        f"AOL={m4['aol_db']:.2f} dB, PM={m4['pm_deg']:.2f} deg"
    )
    return summary


def export_testbench_figures() -> None:
    """Render 4-panel and 7-panel 300-DPI Xschem testbench composites directly from `xschem/tb_*.sch`."""
    out_dir = ROOT / "slides" / "figs"
    out_dir.mkdir(parents=True, exist_ok=True)
    imgs = {tb: _render_sch_to_pil(XDIR / f"{tb}.sch", pad=28) for tb in TESTBENCH_NAMES}

    # Update w3_sch_testbenches.png (4 core block/top testbenches from real Xschem files)
    fig4, axes4 = plt.subplots(2, 2, figsize=(14.0, 8.2), dpi=300, facecolor="#FFFFFF")
    panels4 = [
        ("tb_non_overlap_clk", "(a) tb_non_overlap_clk.sch (.tran 10p 250n, CL=25fF)"),
        ("tb_tg_switch", "(b) tb_tg_switch.sch (.dc Vin 0..1.8V, dVds=1mV)"),
        ("tb_ota_5t", "(c) tb_ota_5t.sch (.op / Open-Loop .ac via Lfb=1GH, Cfb=1GF & .tran)"),
        ("tb_top_sc_lpf", "(d) tb_top_sc_lpf.sch (Coherent Single-Tone .tran FFT, CL=1pF)"),
    ]
    for ax, (tb, ttl) in zip(axes4.flat, panels4):
        ax.imshow(imgs[tb])
        ax.set_title(ttl, fontsize=10.0, fontweight="bold", color="#0369A1", pad=5)
        for sp in ax.spines.values():
            sp.set_edgecolor("#BAE6FD")
            sp.set_linewidth(1.0)
        ax.set_xticks([])
        ax.set_yticks([])
    fig4.tight_layout()
    fig4.savefig(out_dir / "w3_sch_testbenches.png", dpi=300, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig4)
    print("[OK] Rendered crisp 300-DPI composite: w3_sch_testbenches.png")

    # Render complete 7-testbench overview (4 rows x 2 cols, top_bode spanning or 2x4 grid)
    fig7 = plt.figure(figsize=(15.0, 13.5), dpi=300, facecolor="#FFFFFF")
    gs = fig7.add_gridspec(4, 2, hspace=0.18, wspace=0.10)
    panels7 = [
        ("tb_logic_cells", "(a) tb_logic_cells.sch (inv_cell, nand2_cell, and2_cell)", (0, 0)),
        ("tb_non_overlap_clk", "(b) tb_non_overlap_clk.sch (Block 1: non_overlap_clk)", (0, 1)),
        ("tb_tg_switch", "(c) tb_tg_switch.sch (Block 2: tg_switch vs. NMOS/PMOS)", (1, 0)),
        ("tb_sc_core", "(d) tb_sc_core.sch (Block 3: sc_core Charge Sharing + XDUM2)", (1, 1)),
        ("tb_ota_5t", "(e) tb_ota_5t.sch (Block 4: ota_5t .op / .ac / Step .tran)", (2, 0)),
        ("tb_top_sc_lpf", "(f) tb_top_sc_lpf.sch (Top-Level Coherent FFT)", (2, 1)),
        ("tb_top_bode", "(g) tb_top_bode.sch (Top-Level 11-Tone Schroeder Multisine Bode)", (3, slice(None))),
    ]
    for tb, ttl, loc in panels7:
        ax = fig7.add_subplot(gs[loc])
        ax.imshow(imgs[tb])
        ax.set_title(ttl, fontsize=10.0, fontweight="bold", color="#0C4A6E", pad=5)
        for sp in ax.spines.values():
            sp.set_edgecolor("#BAE6FD")
            sp.set_linewidth(1.0)
        ax.set_xticks([])
        ax.set_yticks([])
    fig7.savefig(out_dir / "w3_sch_all_testbenches.png", dpi=300, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig7)
    print("[OK] Rendered crisp 300-DPI composite: w3_sch_all_testbenches.png")


def run_all_testbenches() -> dict:
    build_all_testbench_schematics()
    netlist_all_testbenches()
    summary = run_and_verify_testbenches()
    export_testbench_figures()
    return summary


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    run_all_testbenches()
