#!/usr/bin/env python3
"""
Generate ERC-clean, IEEE-style hierarchical Xschem schematics for the
2nd-Order Switched-Capacitor Sallen-Key LPF (single 5T-OTA):
  - xschem/sc_sk2_core.sch & .sym
  - xschem/top_sc_lpf_sk2.sch & .sym
Netlists both via `xschem -n -s -q` into `ngspice/*_xschem.spice` and verifies ERC=0.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
XDIR = ROOT / "xschem"
NDIR = ROOT / "ngspice"
FIG_DIR = ROOT / "slides" / "figs"

sys.path.insert(0, str(ROOT / "python"))
from build_xschem_schematics import SchBuilder, _render_sch_to_pil, make_box_symbol  # noqa: E402


def build_sc_sk2_core() -> None:
    b = SchBuilder()
    b.frame(-725, -345, 1180, 300)
    b.title("Block 3 (Upgrade): 2nd-Order SC Sallen-Key MIM Core (sc_sk2_core)", -695, -312, 0.38)
    b.note(
        "CS1 = CS2 = 100 fF (1x MIM) | CA = 1000 fF (10x, Top=VA, Bot=VOUT) | CB = 500 fF (5x) | W/2 Dummy Cancellation on VA & VB",
        -695, -275, 0.24,
    )

    # Supply & clock port bank on far left
    b.inst("devices/iopin.sym", -620, -220, 0, 1, "name=p_vdd lab=VDD")
    b.inst("devices/iopin.sym", -620, -180, 0, 1, "name=p_vss lab=VSS")
    for idx, (pname, py) in enumerate([("PHI1", 90), ("PHI1_B", 130), ("PHI2", 170), ("PHI2_B", 210)]):
        b.inst("devices/ipin.sym", -620, py, 0, 0, f"name=p_clk{idx} lab={pname}")
        b.wire(-620, py, -575, py, pname)

    # VIN input & XTG1 at (-450, 0)
    b.inst("devices/ipin.sym", -590, 0, 0, 0, "name=p_vin lab=VIN")
    b.wire(-590, 0, -538, 0)
    b.inst("tg_switch.sym", -450, 0, 0, 0, "name=XTG1",
           [(-538, 0), (-362, 0), (-482, -68), (-418, -68), (-482, 68), (-418, 68)])
    b.inst("devices/lab_pin.sym", -482, -68, 0, 0, "name=l_tg1_pb lab=PHI1_B")
    b.inst("devices/lab_pin.sym", -418, -68, 0, 1, "name=l_tg1_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", -482, 68, 0, 0, "name=l_tg1_p lab=PHI1")
    b.inst("devices/lab_pin.sym", -418, 68, 0, 1, "name=l_tg1_vss lab=VSS")

    # Node V_CS1 -> XCS1 (100 fF, MF=1)
    b.wire(-362, 0, -188, 0, "V_CS1")
    b.wire(-275, 0, -275, 95)
    b.inst("sky130_fd_pr/cap_mim_m3_1.sym", -275, 125, 0, 0,
           "name=CS1 model=cap_mim_m3_1 W=4.85 L=9.85 MF=1", [(-275, 95), (-275, 155)])
    b.wire(-275, 155, -275, 200)
    b.inst("devices/lab_pin.sym", -275, 200, 0, 0, "name=l_cs1_vss lab=VSS")

    # XTG2 at (-100, 0) -> Node VA
    b.inst("tg_switch.sym", -100, 0, 0, 0, "name=XTG2",
           [(-188, 0), (-12, 0), (-132, -68), (-68, -68), (-132, 68), (-68, 68)])
    b.inst("devices/lab_pin.sym", -132, -68, 0, 0, "name=l_tg2_pb lab=PHI2_B")
    b.inst("devices/lab_pin.sym", -68, -68, 0, 1, "name=l_tg2_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", -132, 68, 0, 0, "name=l_tg2_p lab=PHI2")
    b.inst("devices/lab_pin.sym", -68, 68, 0, 1, "name=l_tg2_vss lab=VSS")

    # Node VA (-12..342, y=0) -> XCA (1000 fF, MF=10; c0=Top-Plate->VA, c1=Bot-Plate->VOUT)
    b.wire(-12, 0, 342, 0, "VA")
    b.wire(100, 0, 100, 95)
    b.inst("sky130_fd_pr/cap_mim_m3_1.sym", 100, 125, 0, 0,
           "name=CA model=cap_mim_m3_1 W=4.85 L=9.85 MF=10", [(100, 95), (100, 155)])
    b.wire(100, 155, 100, 250)
    b.wire(100, 250, 1110, 250, "VOUT")
    b.inst("devices/ipin.sym", 1110, 250, 0, 1, "name=p_vout lab=VOUT")

    # Dummy compensation on VA for XTG2 (PHI2) & XTG3 (PHI1)
    b.wire(10, -165, 10, 0)
    b.inst("tg_dummy.sym", 95, -165, 0, 0, "name=XDUM_A2",
           [(10, -165), (65, -229), (125, -229), (65, -101), (125, -101)])
    b.inst("devices/lab_pin.sym", 65, -229, 0, 0, "name=l_da2_gp lab=PHI2")
    b.inst("devices/lab_pin.sym", 125, -229, 0, 1, "name=l_da2_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 65, -101, 0, 0, "name=l_da2_gn lab=PHI2_B")
    b.inst("devices/lab_pin.sym", 125, -101, 0, 1, "name=l_da2_vss lab=VSS")

    b.wire(230, -165, 230, 0)
    b.inst("tg_dummy.sym", 315, -165, 0, 0, "name=XDUM_A1",
           [(230, -165), (285, -229), (345, -229), (285, -101), (345, -101)])
    b.inst("devices/lab_pin.sym", 285, -229, 0, 0, "name=l_da1_gp lab=PHI1")
    b.inst("devices/lab_pin.sym", 345, -229, 0, 1, "name=l_da1_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 285, -101, 0, 0, "name=l_da1_gn lab=PHI1_B")
    b.inst("devices/lab_pin.sym", 345, -101, 0, 1, "name=l_da1_vss lab=VSS")

    # XTG3 at (430, 0) -> Node V_CS2
    b.inst("tg_switch.sym", 430, 0, 0, 0, "name=XTG3",
           [(342, 0), (518, 0), (398, -68), (462, -68), (398, 68), (462, 68)])
    b.inst("devices/lab_pin.sym", 398, -68, 0, 0, "name=l_tg3_pb lab=PHI1_B")
    b.inst("devices/lab_pin.sym", 462, -68, 0, 1, "name=l_tg3_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 398, 68, 0, 0, "name=l_tg3_p lab=PHI1")
    b.inst("devices/lab_pin.sym", 462, 68, 0, 1, "name=l_tg3_vss lab=VSS")

    # Node V_CS2 -> XCS2 (100 fF, MF=1)
    b.wire(518, 0, 682, 0, "V_CS2")
    b.wire(600, 0, 600, 95)
    b.inst("sky130_fd_pr/cap_mim_m3_1.sym", 600, 125, 0, 0,
           "name=CS2 model=cap_mim_m3_1 W=4.85 L=9.85 MF=1", [(600, 95), (600, 155)])
    b.wire(600, 155, 600, 200)
    b.inst("devices/lab_pin.sym", 600, 200, 0, 0, "name=l_cs2_vss lab=VSS")

    # XTG4 at (770, 0) -> Node VB
    b.inst("tg_switch.sym", 770, 0, 0, 0, "name=XTG4",
           [(682, 0), (858, 0), (738, -68), (802, -68), (738, 68), (802, 68)])
    b.inst("devices/lab_pin.sym", 738, -68, 0, 0, "name=l_tg4_pb lab=PHI2_B")
    b.inst("devices/lab_pin.sym", 802, -68, 0, 1, "name=l_tg4_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 738, 68, 0, 0, "name=l_tg4_p lab=PHI2")
    b.inst("devices/lab_pin.sym", 802, 68, 0, 1, "name=l_tg4_vss lab=VSS")

    # Node VB -> XCB (500 fF, MF=5) + XDUM_B (PHI2_B/PHI2) -> opin VB
    b.wire(858, 0, 1110, 0, "VB")
    b.wire(940, 0, 940, 95)
    b.inst("sky130_fd_pr/cap_mim_m3_1.sym", 940, 125, 0, 0,
           "name=CB model=cap_mim_m3_1 W=4.85 L=9.85 MF=5", [(940, 95), (940, 155)])
    b.wire(940, 155, 940, 200)
    b.inst("devices/lab_pin.sym", 940, 200, 0, 0, "name=l_cb_vss lab=VSS")

    b.wire(890, -165, 890, 0)
    b.inst("tg_dummy.sym", 975, -165, 0, 0, "name=XDUM_B",
           [(890, -165), (945, -229), (1005, -229), (945, -101), (1005, -101)])
    b.inst("devices/lab_pin.sym", 945, -229, 0, 0, "name=l_db_gp lab=PHI2")
    b.inst("devices/lab_pin.sym", 1005, -229, 0, 1, "name=l_db_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 945, -101, 0, 0, "name=l_db_gn lab=PHI2_B")
    b.inst("devices/lab_pin.sym", 1005, -101, 0, 1, "name=l_db_vss lab=VSS")

    b.inst("devices/opin.sym", 1110, 0, 0, 0, "name=p_vb lab=VB")

    (XDIR / "sc_sk2_core.sch").write_text(b.render())
    (XDIR / "sc_sk2_core.sym").write_text(
        make_box_symbol(
            "SC SALLEN-KEY CORE (2ND)",
            left_pins=[("VIN", -40, "in"), ("PHI1", -12, "in"), ("PHI1_B", 14, "in"), ("PHI2", 40, "in"), ("PHI2_B", 66, "in")],
            right_pins=[("VB", -40, "out"), ("VOUT", 35, "in")],
            top_pins=[("VDD", 0, "inout")],
            bot_pins=[("VSS", 0, "inout")],
            pin_order=["VIN", "VOUT", "VB", "PHI1", "PHI1_B", "PHI2", "PHI2_B", "VDD", "VSS"],
            w_half=125,
            h_half=90,
            stub_tb=30,
        )
    )


def build_top_sc_lpf_sk2() -> None:
    b = SchBuilder()
    b.frame(-615, -270, 735, 235)
    b.title("2nd-Order Switched-Capacitor Sallen-Key LPF (top_sc_lpf_sk2 -- Single 5T-OTA)", -585, -236, 0.36)
    b.note(
        "f_clk = 10 MHz | CS1=CS2=100 fF, CA=1000 fF, CB=500 fF (Q=0.707) | fc_SC2 = 177.63 kHz | Single 5T-OTA (AOL=41.6 dB)",
        -585, -198, 0.23,
    )

    b.inst("devices/iopin.sym", -500, -135, 0, 1, "name=p_vdd lab=VDD")
    b.inst("devices/iopin.sym", -500, -95, 0, 1, "name=p_vss lab=VSS")

    # 1. XCLK at (-360, 40)
    b.inst("devices/ipin.sym", -530, 40, 0, 0, "name=p_clk lab=CLK")
    b.wire(-530, 40, -495, 40)
    b.inst("non_overlap_clk.sym", -360, 40, 0, 0, "name=XCLK",
           [(-495, 40), (-225, -5), (-225, 25), (-225, 55), (-225, 85), (-360, -65), (-360, 145)])
    b.inst("devices/lab_pin.sym", -360, -65, 0, 0, "name=l_clk_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", -360, 145, 0, 0, "name=l_clk_vss lab=VSS")

    # 2. XSC_SK2 at (25, 20): w_half=125+20=145, h_half=90+30=120
    # Left: VIN=(-120,-20), PHI1=(-120,8), PHI1_B=(-120,34), PHI2=(-120,60), PHI2_B=(-120,86)
    # Right: VB=(170,-20), VOUT=(170,55)
    # Top/Bot: VDD=(25,-100), VSS=(25,140)
    b.inst("devices/ipin.sym", -205, -100, 0, 0, "name=p_vin lab=VIN")
    b.wire(-205, -100, -145, -100)
    b.wire(-145, -100, -145, -20)
    b.wire(-145, -20, -120, -20)

    b.wire(-225, -5, -170, -5, "PHI1")
    b.wire(-170, -5, -170, 8)
    b.wire(-170, 8, -120, 8)

    b.wire(-225, 25, -185, 25, "PHI1_B")
    b.wire(-185, 25, -185, 34)
    b.wire(-185, 34, -120, 34)

    b.wire(-225, 55, -185, 55, "PHI2")
    b.wire(-185, 55, -185, 60)
    b.wire(-185, 60, -120, 60)

    b.wire(-225, 85, -170, 85, "PHI2_B")
    b.wire(-170, 85, -170, 86)
    b.wire(-170, 86, -120, 86)

    b.inst("sc_sk2_core.sym", 25, 20, 0, 0, "name=XSC_SK2",
           [(-120, -20), (170, 55), (170, -20), (-120, 8), (-120, 34), (-120, 60), (-120, 86), (25, -100), (25, 140)])
    b.inst("devices/lab_pin.sym", 25, -100, 0, 0, "name=l_sc_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 25, 140, 0, 0, "name=l_sc_vss lab=VSS")

    # 3. Single XOTA at (465, 10): INP=(350,-20), INN=(350,20), IBIAS=(350,55), VOUT=(580,0), VDD=(465,-90), VSS=(465,110)
    b.wire(170, -20, 350, -20, "VB")
    b.inst("ota_5t.sym", 465, 10, 0, 0, "name=XOTA",
           [(350, -20), (350, 20), (350, 55), (580, 0), (465, -90), (465, 110)])
    b.inst("devices/lab_pin.sym", 465, -90, 0, 0, "name=l_ota_vdd lab=VDD")
    b.inst("devices/lab_pin.sym", 465, 110, 0, 0, "name=l_ota_vss lab=VSS")

    # IBIAS routed cleanly inside (300..350) completely clear of x=235 INN feedback line
    b.inst("devices/ipin.sym", 300, 115, 0, 0, "name=p_ib lab=IBIAS")
    b.wire(300, 115, 325, 115)
    b.wire(325, 55, 325, 115)
    b.wire(325, 55, 350, 55)

    # Unity-gain negative feedback + Sallen-Key CA feedback back to XSC_SK2.VOUT (zero wire crossings!)
    b.wire(580, 0, 675, 0, "VOUT")
    b.inst("devices/opin.sym", 675, 0, 0, 0, "name=p_vout lab=VOUT")
    b.wire(615, 0, 615, 175)
    b.wire(205, 175, 615, 175)
    b.wire(235, 20, 235, 175)
    b.wire(235, 20, 350, 20)
    b.wire(205, 55, 205, 175)
    b.wire(170, 55, 205, 55)

    (XDIR / "top_sc_lpf_sk2.sch").write_text(b.render())
    (XDIR / "top_sc_lpf_sk2.sym").write_text(
        make_box_symbol(
            "SKY130 SC-LPF 2ND-SK",
            left_pins=[("VIN", -25, "in"), ("CLK", 5, "in"), ("IBIAS", 35, "in")],
            right_pins=[("VOUT", 0, "out")],
            top_pins=[("VDD", 0, "inout")],
            bot_pins=[("VSS", 0, "inout")],
            pin_order=["VIN", "CLK", "IBIAS", "VOUT", "VDD", "VSS"],
            w_half=105,
            h_half=65,
            stub_tb=28,
        )
    )


def netlist_sk2() -> None:
    NDIR.mkdir(parents=True, exist_ok=True)
    pdk_root = os.environ.get("PDK_ROOT", "/opt/pdk/share/pdk")
    env = {
        **os.environ,
        "PDK_ROOT": pdk_root,
        "PDK": "sky130A",
        "PDKPATH": f"{pdk_root}/sky130A",
        "XSCHEM_USER_LIBRARY_PATH": str(XDIR),
    }
    rcfile = str(XDIR / "xschemrc")
    for sch_file in ("sc_sk2_core.sch", "top_sc_lpf_sk2.sch"):
        out_spice = sch_file.replace(".sch", "_xschem.spice")
        log_file = Path("/tmp") / f"xschem_{sch_file}.log"
        cmd = [
            "xschem",
            "--rcfile", rcfile,
            "-x", "-r", "-q", "-n", "-s",
            "-l", str(log_file),
            "--tcl", "set top_subckt 1",
            "-o", str(NDIR),
            "-N", out_spice,
            str(XDIR / sch_file),
        ]
        res = subprocess.run(cmd, cwd=XDIR, env=env, capture_output=True, text=True, timeout=30)
        sp_path = NDIR / out_spice
        log_txt = log_file.read_text() if log_file.exists() else ""
        if res.returncode != 0 or not sp_path.exists() or "Error:" in log_txt or "Warning:" in log_txt:
            raise RuntimeError(f"ERC/Netlist issue on {sch_file} (rc={res.returncode}):\n{log_txt}\n{res.stdout}\n{res.stderr}")
        cleaned_lines = []
        for ln in sp_path.read_text().splitlines():
            if ln.startswith("**.subckt "):
                cleaned_lines.append(ln[2:])
            elif ln.startswith("**.ends"):
                cleaned_lines.append(".ends")
            elif ln.strip() == ".end":
                continue
            else:
                cleaned_lines.append(ln)
        sp_path.write_text("\n".join(cleaned_lines) + "\n")
        print(f"[ERC=0 OK] Netlisted: xschem/{sch_file} -> ngspice/{out_spice}")


def export_schematic_previews() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name in ("sc_sk2_core", "top_sc_lpf_sk2"):
        im = _render_sch_to_pil(XDIR / f"{name}.sch", pad=32)
        out = FIG_DIR / f"sk2_sch_{name}.png"
        im.save(out, dpi=(300, 300))
        print(f"[OK] Rendered schematic PNG -> {out} ({im.size[0]}x{im.size[1]})")


def main() -> int:
    XDIR.mkdir(parents=True, exist_ok=True)
    build_sc_sk2_core()
    build_top_sc_lpf_sk2()
    netlist_sk2()
    export_schematic_previews()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
