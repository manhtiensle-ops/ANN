#!/usr/bin/env python3
import sys

def make_sch():
    lines = []
    
    # -------------------------------------------------------------------------
    # Header
    # -------------------------------------------------------------------------
    lines.append("v {xschem version=3.4.8RC file_version=1.3}")
    lines.append("G {}")
    lines.append("K {type=subcircuit")
    lines.append("format=\"@name @pinlist @symname\"")
    lines.append("template=\"name=x1\"")
    lines.append("}")
    lines.append("V {}")
    lines.append("S {}")
    lines.append("E {}")

    # -------------------------------------------------------------------------
    # Canvas Border & Main Titles
    # -------------------------------------------------------------------------
    lines.append("L 7 40 40 3260 40 {}")
    lines.append("L 7 3260 40 3260 1960 {}")
    lines.append("L 7 3260 1960 40 1960 {}")
    lines.append("L 7 40 1960 40 40 {}")
    lines.append("T {4-BIT CHARGE-REDISTRIBUTION SAR ADC (FLATTENED TOP-LEVEL)} 80 75 0 0 0.8 0.8 {}")
    lines.append("T {Sky130A PDK | VDD=1.8V, VREF=0.9V, CLK=20MHz | All 4 Blocks Visible on One Canvas} 80 115 0 0 0.35 0.35 {}")

    # -------------------------------------------------------------------------
    # Top-Level Schematic I/O Pins (Left Margin: X=70..340, Y=160..640)
    # -------------------------------------------------------------------------
    lines.append("L 7 70 160 340 160 {}")
    lines.append("L 7 340 160 340 640 {}")
    lines.append("L 7 340 640 70 640 {}")
    lines.append("L 7 70 640 70 160 {}")
    lines.append("T {TOP-LEVEL I/O PINS} 90 175 0 0 0.35 0.35 {}")

    in_pins = [
        ("V_in", 100, 220),
        ("V_ref", 100, 270),
        ("CLK_SYS", 100, 320),
        ("RST", 100, 370),
        ("V_dd", 100, 440),
        ("GND", 100, 490),
    ]
    for name, px, py in in_pins:
        ptype = "iopin" if name in ["V_dd", "GND"] else "ipin"
        lines.append(f"C {{devices/{ptype}.sym}} {px} {py} 0 0 {{name=p_{name} lab={name}}}")
        lines.append(f"N {px} {py} {px+40} {py} {{lab={name}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {px+40} {py} 0 0 {{name=l_p_{name} lab={name}}}")

    out_pins = [
        ("EOC", 210, 220),
        ("B3", 210, 270),
        ("B2", 210, 320),
        ("B1", 210, 370),
        ("B0", 210, 420),
        ("V_dac", 210, 490),
    ]
    for name, px, py in out_pins:
        lines.append(f"N {px} {py} {px+50} {py} {{lab={name}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {px} {py} 2 0 {{name=l_p_{name} lab={name}}}")
        lines.append(f"C {{devices/opin.sym}} {px+50} {py} 0 0 {{name=p_{name} lab={name}}}")

    # =========================================================================
    # ZONE 1 (Top-Left): Transmission Gate Sampling Switch (tg_switch)
    # Box: X in [380, 1000], Y in [160, 1080]
    # =========================================================================
    lines.append("L 7 380 160 1000 160 {}")
    lines.append("L 7 1000 160 1000 1080 {}")
    lines.append("L 7 1000 1080 380 1080 {}")
    lines.append("L 7 380 1080 380 160 {}")
    lines.append("T {ZONE 1: SAMPLING SWITCH (tg_switch)} 400 180 0 0 0.45 0.45 {}")
    lines.append("T {Top-Plate Sampling: Complementary NFET (W=1u) & PFET (W=2.5u)} 400 215 0 0 0.28 0.28 {}")
    lines.append("T {Controlled by SAMPLE / SAMPLE_B | Connects V_in to V_dac} 400 240 0 0 0.25 0.25 {}")

    # NFET M_TG_N: center at (680, 420)
    # D: (700, 390), G: (660, 420), S: (700, 450), B: (700, 420)
    lines.append("""C {sky130_fd_pr/nfet_01v8.sym} 680 420 0 0 {name=M_TG_N
W=1
L=0.15
nf=1
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}""")
    # PFET M_TG_P: center at (680, 640)
    # D: (700, 670), G: (660, 640), S: (700, 610), B: (700, 640)
    lines.append("""C {sky130_fd_pr/pfet_01v8.sym} 680 640 0 0 {name=M_TG_P
W=2.5
L=0.15
nf=1
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}""")

    # Zone 1 Connections
    lines.append("N 700 350 700 390 {lab=V_in}")
    lines.append("C {devices/lab_wire.sym} 700 350 1 0 {name=l_tg_vin1 lab=V_in}")
    lines.append("N 580 420 660 420 {lab=SAMPLE}")
    lines.append("C {devices/lab_wire.sym} 580 420 2 0 {name=l_tg_sample lab=SAMPLE}")
    lines.append("N 700 450 700 490 {lab=V_dac}")
    lines.append("C {devices/lab_wire.sym} 700 490 3 0 {name=l_tg_vdac1 lab=V_dac}")
    lines.append("N 700 420 780 420 {lab=GND}")
    lines.append("C {devices/lab_wire.sym} 780 420 0 0 {name=l_tg_gnd lab=GND}")

    lines.append("N 700 570 700 610 {lab=V_in}")
    lines.append("C {devices/lab_wire.sym} 700 570 1 0 {name=l_tg_vin2 lab=V_in}")
    lines.append("N 580 640 660 640 {lab=SAMPLE_B}")
    lines.append("C {devices/lab_wire.sym} 580 640 2 0 {name=l_tg_sampleb lab=SAMPLE_B}")
    lines.append("N 700 670 700 710 {lab=V_dac}")
    lines.append("C {devices/lab_wire.sym} 700 710 3 0 {name=l_tg_vdac2 lab=V_dac}")
    lines.append("N 700 640 780 640 {lab=V_dd}")
    lines.append("C {devices/lab_wire.sym} 780 640 0 0 {name=l_tg_vdd lab=V_dd}")

    # =========================================================================
    # ZONE 2 (Top-Center): 4-bit CDAC (cdac_4bit)
    # Box: X in [1040, 2060], Y in [160, 1080]
    # =========================================================================
    lines.append("L 7 1040 160 2060 160 {}")
    lines.append("L 7 2060 160 2060 1080 {}")
    lines.append("L 7 2060 1080 1040 1080 {}")
    lines.append("L 7 1040 1080 1040 160 {}")
    lines.append("T {ZONE 2: 4-BIT BINARY-WEIGHTED CDAC (cdac_4bit)} 1060 180 0 0 0.45 0.45 {}")
    lines.append("T {Binary Capacitors: 8C, 4C, 2C, 1C, 1C dummy (Unit C=100fF) | MIM m3_1} 1060 215 0 0 0.28 0.28 {}")
    lines.append("T {Bottom plates driven between 0V and 1.8V by standard-cell buf_2} 1060 240 0 0 0.25 0.25 {}")

    # Common V_dac bus across top plates at Y=360: from 1110 to 1920
    lines.append("N 1110 360 1920 360 {lab=V_dac}")
    lines.append("C {devices/lab_wire.sym} 1110 360 2 0 {name=l_cdac_vdac_top lab=V_dac}")

    # Capacitors C3, C2, C1, C0, C_dummy at Y=460
    caps = [
        ("C3", 8, 8, 1200, 460, "B3_DRV"),
        ("C2", 4, 4, 1380, 460, "B2_DRV"),
        ("C1", 2, 2, 1560, 460, "B1_DRV"),
        ("C0", 1, 1, 1740, 460, "B0_DRV"),
        ("C_dummy", 1, 1, 1920, 460, "GND"),
    ]
    for cname, mf, m, cx, cy, bot_net in caps:
        lines.append(f"N {cx} 360 {cx} {cy-30} {{lab=V_dac}}")
        lines.append(f"""C {{sky130_fd_pr/cap_mim_m3_1.sym}} {cx} {cy} 0 0 {{name={cname}
model=cap_mim_m3_1
W=10
L=5
MF={mf}
m={m}
spiceprefix=X
}}""")
        lines.append(f"N {cx} {cy+30} {cx} {cy+70} {{lab={bot_net}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {cx} {cy+70} 3 0 {{name=l_bot_{cname} lab={bot_net}}}")

    # Drivers at Y=700: buf_2 driving bottom plates
    drivers = [
        ("Xbuf3", 1200, 700, "B3", "B3_DRV"),
        ("Xbuf2", 1380, 700, "B2", "B2_DRV"),
        ("Xbuf1", 1560, 700, "B1", "B1_DRV"),
        ("Xbuf0", 1740, 700, "B0", "B0_DRV"),
    ]
    for bname, bx, by, in_net, out_net in drivers:
        lines.append(f"""C {{sky130_stdcells/buf_2.sym}} {bx} {by} 0 0 {{name={bname}
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}}""")
        lines.append(f"N {bx-70} {by} {bx-40} {by} {{lab={in_net}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {bx-70} {by} 2 0 {{name=l_drvin_{bname} lab={in_net}}}")
        lines.append(f"N {bx+40} {by} {bx+70} {by} {{lab={out_net}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {bx+70} {by} 0 0 {{name=l_drvout_{bname} lab={out_net}}}")

    # =========================================================================
    # ZONE 3 (Top-Right): StrongARM Dynamic Comparator (comparator_strongarm)
    # Box: X in [2100, 3220], Y in [160, 1080]
    # =========================================================================
    lines.append("L 7 2100 160 3220 160 {}")
    lines.append("L 7 3220 160 3220 1080 {}")
    lines.append("L 7 3220 1080 2100 1080 {}")
    lines.append("L 7 2100 1080 2100 160 {}")
    lines.append("T {ZONE 3: STRONGARM DYNAMIC COMPARATOR (comparator_strongarm)} 2120 180 0 0 0.45 0.45 {}")
    lines.append("T {VIP=V_dac, VIN=V_ref(0.9V), Clocked by CLK_COMP | Outputs OUTP & OUTN} 2120 215 0 0 0.28 0.28 {}")
    lines.append("T {OUTN -> COMP_OUT: If V_dac > V_ref -> OUTN=0 (clear bit); If V_dac < V_ref -> OUTN=1 (keep bit)} 2120 240 0 0 0.25 0.25 {}")

    comp_devices = [
        ("M0", "nfet_01v8.sym", 100, 380, 0, 0, 8, 0.15, 1, 2, "nfet_01v8"),
        ("M1", "nfet_01v8.sym", -100, 200, 0, 0, 4, 0.15, 1, 2, "nfet_01v8"),
        ("M2", "nfet_01v8.sym", 300, 200, 0, 0, 4, 0.15, 1, 2, "nfet_01v8"),
        ("M3", "nfet_01v8.sym", -100, 0, 0, 0, 3, 0.15, 1, 2, "nfet_01v8"),
        ("M4", "nfet_01v8.sym", 300, 0, 0, 0, 3, 0.15, 1, 2, "nfet_01v8"),
        ("M5", "pfet_01v8.sym", -100, -200, 0, 0, 6, 0.15, 1, 2, "pfet_01v8"),
        ("M6", "pfet_01v8.sym", 300, -200, 0, 0, 6, 0.15, 1, 2, "pfet_01v8"),
        ("M7", "pfet_01v8.sym", -300, -200, 0, 0, 2, 0.15, 1, 1, "pfet_01v8"),
        ("M8", "pfet_01v8.sym", 500, -200, 0, 0, 2, 0.15, 1, 1, "pfet_01v8"),
        ("M9", "pfet_01v8.sym", -300, 0, 0, 0, 2, 0.15, 1, 1, "pfet_01v8"),
        ("M10", "pfet_01v8.sym", 500, 0, 0, 0, 2, 0.15, 1, 1, "pfet_01v8"),
    ]
    dx, dy = 2600, 560
    for mname, msym, mx, my, rot, flip, mw, ml, mnf, mmult, mmodel in comp_devices:
        lines.append(f"""C {{sky130_fd_pr/{msym}}} {mx+dx} {my+dy} {rot} {flip} {{name={mname}_comp
W={mw}
L={ml}
nf={mnf}
mult={mmult}
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model={mmodel}
spiceprefix=X
}}""")

    comp_wires_labels = [
        (120, 320, 120, 350, "S_tail", 120, 320, 1),
        (50, 380, 80, 380, "CLK_COMP", 50, 380, 0),
        (120, 410, 120, 440, "GND", 120, 440, 3),
        (120, 380, 150, 380, "GND", 150, 380, 2),
        (-80, 140, -80, 170, "D1", -80, 140, 1),
        (-160, 200, -120, 200, "V_dac", -160, 200, 0),
        (-80, 230, -80, 260, "S_tail", -80, 260, 3),
        (-80, 200, -50, 200, "GND", -50, 200, 2),
        (320, 140, 320, 170, "D2", 320, 140, 1),
        (240, 200, 280, 200, "V_ref", 240, 200, 0),
        (320, 230, 320, 260, "S_tail", 320, 260, 3),
        (320, 200, 350, 200, "GND", 350, 200, 2),
        (-80, -60, -80, -30, "OUTN", -80, -60, 1),
        (-150, 0, -120, 0, "OUTP", -150, 0, 0),
        (-80, 30, -80, 60, "D1", -80, 60, 3),
        (-80, 0, -50, 0, "GND", -50, 0, 2),
        (320, -60, 320, -30, "OUTP", 320, -60, 1),
        (250, 0, 280, 0, "OUTN", 250, 0, 0),
        (320, 30, 320, 60, "D2", 320, 60, 3),
        (320, 0, 350, 0, "GND", 350, 0, 2),
        (-80, -260, -80, -230, "V_dd", -80, -260, 1),
        (-80, -170, -80, -140, "OUTN", -80, -140, 3),
        (-150, -200, -120, -200, "OUTP", -150, -200, 0),
        (-80, -200, -50, -200, "V_dd", -50, -200, 2),
        (320, -260, 320, -230, "V_dd", 320, -260, 1),
        (320, -170, 320, -140, "OUTP", 320, -140, 3),
        (250, -200, 280, -200, "OUTN", 250, -200, 0),
        (320, -200, 350, -200, "V_dd", 350, -200, 2),
        (-280, -260, -280, -230, "V_dd", -280, -260, 1),
        (-280, -170, -280, -140, "OUTN", -280, -140, 3),
        (-350, -200, -320, -200, "CLK_COMP", -350, -200, 0),
        (-280, -200, -250, -200, "V_dd", -250, -200, 2),
        (520, -260, 520, -230, "V_dd", 520, -260, 1),
        (520, -170, 520, -140, "OUTP", 520, -140, 3),
        (450, -200, 480, -200, "CLK_COMP", 450, -200, 0),
        (520, -200, 550, -200, "V_dd", 550, -200, 2),
        (-280, -60, -280, -30, "V_dd", -280, -60, 1),
        (-280, 30, -280, 60, "D1", -280, 60, 3),
        (-350, 0, -320, 0, "CLK_COMP", -350, 0, 0),
        (-280, 0, -250, 0, "V_dd", -250, 0, 2),
        (520, -60, 520, -30, "V_dd", 520, -60, 1),
        (520, 30, 520, 60, "D2", 520, 60, 3),
        (450, 0, 480, 0, "CLK_COMP", 450, 0, 0),
        (520, 0, 550, 0, "V_dd", 550, 0, 2),
    ]
    idx = 1
    for x1, y1, x2, y2, net, lx, ly, lrot in comp_wires_labels:
        lines.append(f"N {x1+dx} {y1+dy} {x2+dx} {y2+dy} {{lab={net}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {lx+dx} {ly+dy} {lrot} 0 {{name=l_comp_{idx} lab={net}}}")
        idx += 1

    lines.append(f"N {360+dx} {-140+dy} {400+dx} {-140+dy} {{lab=OUTP}}")
    lines.append(f"C {{devices/lab_wire.sym}} {400+dx} {-140+dy} 0 0 {{name=l_comp_outp lab=OUTP}}")
    lines.append(f"N {-40+dx} {-140+dy} {0+dx} {-140+dy} {{lab=OUTN}}")
    lines.append(f"C {{devices/lab_wire.sym}} {-40+dx} {-140+dy} 2 0 {{name=l_comp_outn lab=OUTN}}")

    # =========================================================================
    # ZONE 4 (Bottom): SAR Control Logic (sar_logic_4bit)
    # Box: X in [380, 3220], Y in [1120, 1920]
    # =========================================================================
    lines.append("L 7 380 1120 3220 1120 {}")
    lines.append("L 7 3220 1120 3220 1920 {}")
    lines.append("L 7 3220 1920 380 1920 {}")
    lines.append("L 7 380 1920 380 1120 {}")
    lines.append("T {ZONE 4: SAR CONTROL LOGIC (sar_logic_4bit)} 400 1140 0 0 0.45 0.45 {}")
    lines.append("T {Standard Cells (sky130_fd_sc_hd): 6-State Ring Counter, CLK_COMP Gating, and 4-Bit SAR Code Register} 400 1175 0 0 0.28 0.28 {}")
    lines.append("T {Mid-Scale Init: SAMPLE forces B3=1, B2=0, B1=0, B0=0 | Q-clocked flip-flops hold decisions glitch-free} 400 1200 0 0 0.25 0.25 {}")

    # -------------------------------------------------------------------------
    # Zone 4A: Clocks & Inverters (Y=1290)
    # -------------------------------------------------------------------------
    lines.append("T {Clocks & Reset} 440 1245 0 0 0.3 0.3 {}")
    # Xinv_rst: RST -> RST_B at (500, 1290)
    lines.append("""C {sky130_stdcells/inv_1.sym} 500 1290 0 0 {name=Xinv_rst
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 440 1290 460 1290 {lab=RST}")
    lines.append("C {devices/lab_wire.sym} 440 1290 2 0 {name=l_rst_in lab=RST}")
    lines.append("N 540 1290 560 1290 {lab=RST_B}")
    lines.append("C {devices/lab_wire.sym} 560 1290 0 0 {name=l_rst_b lab=RST_B}")

    # Xinv_clk: CLK_SYS -> CLK_B at (660, 1290)
    lines.append("""C {sky130_stdcells/inv_1.sym} 660 1290 0 0 {name=Xinv_clk
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 600 1290 620 1290 {lab=CLK_SYS}")
    lines.append("C {devices/lab_wire.sym} 600 1290 2 0 {name=l_clksys_in lab=CLK_SYS}")
    lines.append("N 700 1290 720 1290 {lab=CLK_B}")
    lines.append("C {devices/lab_wire.sym} 720 1290 0 0 {name=l_clk_b lab=CLK_B}")

    # -------------------------------------------------------------------------
    # Zone 4B: 6-State Ring Counter (Y=1290, pitch=350)
    # Xff0=950, Xff1=1300, Xff2=1650, Xff3=2000, Xff4=2350, Xff5=2700
    # -------------------------------------------------------------------------
    lines.append("T {6-State Ring Counter (SAMPLE, Q1, Q2, Q3, Q4, EOC)} 820 1245 0 0 0.3 0.3 {}")
    
    # Xinv_q5: EOC -> Q5_B at (800, 1290)
    lines.append("""C {sky130_stdcells/inv_1.sym} 800 1290 0 0 {name=Xinv_q5
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 740 1290 760 1290 {lab=EOC}")
    lines.append("C {devices/lab_wire.sym} 740 1290 2 0 {name=l_q5_in lab=EOC}")
    lines.append("N 840 1290 860 1290 {lab=Q5_B}")
    lines.append("C {devices/lab_wire.sym} 860 1290 0 0 {name=l_q5_b lab=Q5_B}")

    # Xff0 at (960, 1290)
    lines.append("""C {sky130_stdcells/dfrtp_1.sym} 960 1290 0 0 {name=Xff0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 840 1270 870 1270 {lab=CLK_SYS}")
    lines.append("C {devices/lab_wire.sym} 840 1270 2 0 {name=l_ff0_clk lab=CLK_SYS}")
    lines.append("N 840 1290 870 1290 {lab=Q5_B}")
    lines.append("C {devices/lab_wire.sym} 840 1290 2 0 {name=l_ff0_d lab=Q5_B}")
    lines.append("N 840 1310 870 1310 {lab=RST_B}")
    lines.append("C {devices/lab_wire.sym} 840 1310 2 0 {name=l_ff0_rst lab=RST_B}")
    lines.append("N 1050 1270 1080 1270 {lab=SAMPLE_B}")
    lines.append("C {devices/lab_wire.sym} 1080 1270 0 0 {name=l_ff0_q lab=SAMPLE_B}")

    # Xinv_q0: SAMPLE_B -> SAMPLE at (1160, 1270)
    lines.append("""C {sky130_stdcells/inv_1.sym} 1160 1270 0 0 {name=Xinv_q0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1100 1270 1120 1270 {lab=SAMPLE_B}")
    lines.append("C {devices/lab_wire.sym} 1100 1270 2 0 {name=l_q0_in lab=SAMPLE_B}")
    lines.append("N 1200 1270 1230 1270 {lab=SAMPLE}")
    lines.append("C {devices/lab_wire.sym} 1230 1270 0 0 {name=l_q0_out lab=SAMPLE}")

    # Ring Counter FF1..FF5 (X=1350, 1700, 2050, 2400, 2750)
    ring_ffs = [
        ("Xff1", 1400, 1290, "SAMPLE", "Q1"),
        ("Xff2", 1750, 1290, "Q1", "Q2"),
        ("Xff3", 2100, 1290, "Q2", "Q3"),
        ("Xff4", 2450, 1290, "Q3", "Q4"),
        ("Xff5", 2800, 1290, "Q4", "EOC"),
    ]
    for ffname, ffx, ffy, din, qout in ring_ffs:
        lines.append(f"""C {{sky130_stdcells/dfrtp_1.sym}} {ffx} {ffy} 0 0 {{name={ffname}
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}}""")
        # CLK pin at (ffx-90, ffy-20)
        lines.append(f"N {ffx-130} {ffy-20} {ffx-90} {ffy-20} {{lab=CLK_SYS}}")
        lines.append(f"C {{devices/lab_wire.sym}} {ffx-130} {ffy-20} 2 0 {{name=l_clk_{ffname} lab=CLK_SYS}}")
        # D pin at (ffx-90, ffy)
        lines.append(f"N {ffx-130} {ffy} {ffx-90} {ffy} {{lab={din}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {ffx-130} {ffy} 2 0 {{name=l_d_{ffname} lab={din}}}")
        # RESET_B pin at (ffx-90, ffy+20)
        lines.append(f"N {ffx-130} {ffy+20} {ffx-90} {ffy+20} {{lab=RST_B}}")
        lines.append(f"C {{devices/lab_wire.sym}} {ffx-130} {ffy+20} 2 0 {{name=l_rst_{ffname} lab=RST_B}}")
        # Q pin at (ffx+90, ffy-20)
        lines.append(f"N {ffx+90} {ffy-20} {ffx+130} {ffy-20} {{lab={qout}}}")
        lines.append(f"C {{devices/lab_wire.sym}} {ffx+130} {ffy-20} 0 0 {{name=l_q_{ffname} lab={qout}}}")

    # -------------------------------------------------------------------------
    # Zone 4C: Comparator Clock & Timing Signals (Y=1460..1560)
    # -------------------------------------------------------------------------
    lines.append("T {Comparator Clock Gating & Timing Logic} 440 1410 0 0 0.3 0.3 {}")
    
    # Xnor_q0_q5: SAMPLE, EOC -> NOT_Q0_OR_Q5 at (540, 1470)
    lines.append("""C {sky130_stdcells/nor2_1.sym} 540 1470 0 0 {name=Xnor_q0_q5
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 450 1450 480 1450 {lab=SAMPLE}")
    lines.append("C {devices/lab_wire.sym} 450 1450 2 0 {name=l_norq_sample lab=SAMPLE}")
    lines.append("N 450 1490 480 1490 {lab=EOC}")
    lines.append("C {devices/lab_wire.sym} 450 1490 2 0 {name=l_norq_eoc lab=EOC}")
    lines.append("N 600 1470 630 1470 {lab=NOT_Q0_OR_Q5}")
    lines.append("C {devices/lab_wire.sym} 630 1470 0 0 {name=l_norq_out lab=NOT_Q0_OR_Q5}")

    # Xmux_clk_comp: A0=GND, A1=CLK_B, S=NOT_Q0_OR_Q5 -> CLK_COMP at (770, 1470)
    lines.append("""C {sky130_stdcells/mux2_1.sym} 770 1470 0 0 {name=Xmux_clk_comp
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 700 1450 730 1450 {lab=GND}")
    lines.append("C {devices/lab_wire.sym} 700 1450 2 0 {name=l_mclk_gnd lab=GND}")
    lines.append("N 700 1490 730 1490 {lab=CLK_B}")
    lines.append("C {devices/lab_wire.sym} 700 1490 2 0 {name=l_mclk_clkb lab=CLK_B}")
    lines.append("N 700 1530 730 1530 {lab=NOT_Q0_OR_Q5}")
    lines.append("C {devices/lab_wire.sym} 700 1530 2 0 {name=l_mclk_s lab=NOT_Q0_OR_Q5}")
    lines.append("N 810 1470 840 1470 {lab=CLK_COMP}")
    lines.append("C {devices/lab_wire.sym} 840 1470 0 0 {name=l_mclk_out lab=CLK_COMP}")

    # 1. Xor_sample_q1: SAMPLE, Q1 -> SAMPLE_OR_Q1 at (1040, 1470)
    lines.append("""C {sky130_stdcells/or2_1.sym} 1040 1470 0 0 {name=Xor_sample_q1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 950 1450 980 1450 {lab=SAMPLE}")
    lines.append("C {devices/lab_wire.sym} 950 1450 2 0 {name=l_orsq_s lab=SAMPLE}")
    lines.append("N 950 1490 980 1490 {lab=Q1}")
    lines.append("C {devices/lab_wire.sym} 950 1490 2 0 {name=l_orsq_q1 lab=Q1}")
    lines.append("N 1100 1470 1130 1470 {lab=SAMPLE_OR_Q1}")
    lines.append("C {devices/lab_wire.sym} 1130 1470 0 0 {name=l_orsq_out lab=SAMPLE_OR_Q1}")

    # 2. Xinv_active2: SAMPLE_OR_Q1 -> ACTIVE_2 at (1270, 1470)
    lines.append("""C {sky130_stdcells/inv_1.sym} 1270 1470 0 0 {name=Xinv_active2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1200 1470 1230 1470 {lab=SAMPLE_OR_Q1}")
    lines.append("C {devices/lab_wire.sym} 1200 1470 2 0 {name=l_inva2_in lab=SAMPLE_OR_Q1}")
    lines.append("N 1310 1470 1340 1470 {lab=ACTIVE_2}")
    lines.append("C {devices/lab_wire.sym} 1340 1470 0 0 {name=l_inva2_out lab=ACTIVE_2}")

    # 3. Xnor_active1: SAMPLE_OR_Q1, Q2 -> ACTIVE_1 at (1540, 1470)
    lines.append("""C {sky130_stdcells/nor2_1.sym} 1540 1470 0 0 {name=Xnor_active1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1450 1450 1480 1450 {lab=SAMPLE_OR_Q1}")
    lines.append("C {devices/lab_wire.sym} 1450 1450 2 0 {name=l_nora1_sq lab=SAMPLE_OR_Q1}")
    lines.append("N 1450 1490 1480 1490 {lab=Q2}")
    lines.append("C {devices/lab_wire.sym} 1450 1490 2 0 {name=l_nora1_q2 lab=Q2}")
    lines.append("N 1600 1470 1630 1470 {lab=ACTIVE_1}")
    lines.append("C {devices/lab_wire.sym} 1630 1470 0 0 {name=l_nora1_out lab=ACTIVE_1}")

    # 4. Xor_active0: Q4, EOC -> ACTIVE_0 at (1820, 1470)
    lines.append("""C {sky130_stdcells/or2_1.sym} 1820 1470 0 0 {name=Xor_active0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1730 1450 1760 1450 {lab=Q4}")
    lines.append("C {devices/lab_wire.sym} 1730 1450 2 0 {name=l_ora0_q4 lab=Q4}")
    lines.append("N 1730 1490 1760 1490 {lab=EOC}")
    lines.append("C {devices/lab_wire.sym} 1730 1490 2 0 {name=l_ora0_eoc lab=EOC}")
    lines.append("N 1880 1470 1910 1470 {lab=ACTIVE_0}")
    lines.append("C {devices/lab_wire.sym} 1910 1470 0 0 {name=l_ora0_out lab=ACTIVE_0}")

    # -------------------------------------------------------------------------
    # Zone 4D: 4-Bit SAR Code Register & Output Slices (Y=1720)
    # -------------------------------------------------------------------------
    lines.append("T {4-Bit SAR Register & Output Slices (Bit 3, Bit 2, Bit 1, Bit 0)} 420 1640 0 0 0.35 0.35 {}")

    # --- BIT 3 SLICE (X=480..950) ---
    lines.append("T {Bit 3 Slice (MSB)} 480 1670 0 0 0.28 0.28 {}")
    lines.append("""C {sky130_stdcells/dfrtp_1.sym} 580 1740 0 0 {name=Xff_b3
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 460 1720 490 1720 {lab=Q2}")
    lines.append("C {devices/lab_wire.sym} 460 1720 2 0 {name=l_ffb3_clk lab=Q2}")
    lines.append("N 460 1740 490 1740 {lab=OUTN}")
    lines.append("C {devices/lab_wire.sym} 460 1740 2 0 {name=l_ffb3_d lab=OUTN}")
    lines.append("N 460 1760 490 1760 {lab=RST_B}")
    lines.append("C {devices/lab_wire.sym} 460 1760 2 0 {name=l_ffb3_rst lab=RST_B}")
    lines.append("N 670 1720 700 1720 {lab=B3_REG}")
    lines.append("C {devices/lab_wire.sym} 700 1720 0 0 {name=l_ffb3_q lab=B3_REG}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 840 1740 0 0 {name=Xmux_b3
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 770 1720 800 1720 {lab=B3_REG}")
    lines.append("C {devices/lab_wire.sym} 770 1720 2 0 {name=l_mb3_a0 lab=B3_REG}")
    lines.append("N 770 1760 800 1760 {lab=V_dd}")
    lines.append("C {devices/lab_wire.sym} 770 1760 2 0 {name=l_mb3_a1 lab=V_dd}")
    lines.append("N 770 1800 800 1800 {lab=SAMPLE_OR_Q1}")
    lines.append("C {devices/lab_wire.sym} 770 1800 2 0 {name=l_mb3_s lab=SAMPLE_OR_Q1}")
    lines.append("N 880 1740 910 1740 {lab=B3}")
    lines.append("C {devices/lab_wire.sym} 910 1740 0 0 {name=l_mb3_out lab=B3}")

    # --- BIT 2 SLICE (X=1060..1650) ---
    lines.append("T {Bit 2 Slice} 1060 1670 0 0 0.28 0.28 {}")
    lines.append("""C {sky130_stdcells/dfrtp_1.sym} 1160 1740 0 0 {name=Xff_b2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1040 1720 1070 1720 {lab=Q3}")
    lines.append("C {devices/lab_wire.sym} 1040 1720 2 0 {name=l_ffb2_clk lab=Q3}")
    lines.append("N 1040 1740 1070 1740 {lab=OUTN}")
    lines.append("C {devices/lab_wire.sym} 1040 1740 2 0 {name=l_ffb2_d lab=OUTN}")
    lines.append("N 1040 1760 1070 1760 {lab=RST_B}")
    lines.append("C {devices/lab_wire.sym} 1040 1760 2 0 {name=l_ffb2_rst lab=RST_B}")
    lines.append("N 1250 1720 1280 1720 {lab=B2_REG}")
    lines.append("C {devices/lab_wire.sym} 1280 1720 0 0 {name=l_ffb2_q lab=B2_REG}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 1420 1740 0 0 {name=Xmux_b2_cand
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1350 1720 1380 1720 {lab=B2_REG}")
    lines.append("C {devices/lab_wire.sym} 1350 1720 2 0 {name=l_mb2c_a0 lab=B2_REG}")
    lines.append("N 1350 1760 1380 1760 {lab=V_dd}")
    lines.append("C {devices/lab_wire.sym} 1350 1760 2 0 {name=l_mb2c_a1 lab=V_dd}")
    lines.append("N 1350 1800 1380 1800 {lab=Q2}")
    lines.append("C {devices/lab_wire.sym} 1350 1800 2 0 {name=l_mb2c_s lab=Q2}")
    lines.append("N 1460 1740 1490 1740 {lab=B2_CAND}")
    lines.append("C {devices/lab_wire.sym} 1490 1740 0 0 {name=l_mb2c_out lab=B2_CAND}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 1590 1740 0 0 {name=Xmux_b2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1520 1720 1550 1720 {lab=GND}")
    lines.append("C {devices/lab_wire.sym} 1520 1720 2 0 {name=l_mb2_a0 lab=GND}")
    lines.append("N 1520 1760 1550 1760 {lab=B2_CAND}")
    lines.append("C {devices/lab_wire.sym} 1520 1760 2 0 {name=l_mb2_a1 lab=B2_CAND}")
    lines.append("N 1520 1800 1550 1800 {lab=ACTIVE_2}")
    lines.append("C {devices/lab_wire.sym} 1520 1800 2 0 {name=l_mb2_s lab=ACTIVE_2}")
    lines.append("N 1630 1740 1660 1740 {lab=B2}")
    lines.append("C {devices/lab_wire.sym} 1660 1740 0 0 {name=l_mb2_out lab=B2}")

    # --- BIT 1 SLICE (X=1760..2350) ---
    lines.append("T {Bit 1 Slice} 1760 1670 0 0 0.28 0.28 {}")
    lines.append("""C {sky130_stdcells/dfrtp_1.sym} 1860 1740 0 0 {name=Xff_b1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 1740 1720 1770 1720 {lab=Q4}")
    lines.append("C {devices/lab_wire.sym} 1740 1720 2 0 {name=l_ffb1_clk lab=Q4}")
    lines.append("N 1740 1740 1770 1740 {lab=OUTN}")
    lines.append("C {devices/lab_wire.sym} 1740 1740 2 0 {name=l_ffb1_d lab=OUTN}")
    lines.append("N 1740 1760 1770 1760 {lab=RST_B}")
    lines.append("C {devices/lab_wire.sym} 1740 1760 2 0 {name=l_ffb1_rst lab=RST_B}")
    lines.append("N 1950 1720 1980 1720 {lab=B1_REG}")
    lines.append("C {devices/lab_wire.sym} 1980 1720 0 0 {name=l_ffb1_q lab=B1_REG}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 2120 1740 0 0 {name=Xmux_b1_cand
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 2050 1720 2080 1720 {lab=B1_REG}")
    lines.append("C {devices/lab_wire.sym} 2050 1720 2 0 {name=l_mb1c_a0 lab=B1_REG}")
    lines.append("N 2050 1760 2080 1760 {lab=V_dd}")
    lines.append("C {devices/lab_wire.sym} 2050 1760 2 0 {name=l_mb1c_a1 lab=V_dd}")
    lines.append("N 2050 1800 2080 1800 {lab=Q3}")
    lines.append("C {devices/lab_wire.sym} 2050 1800 2 0 {name=l_mb1c_s lab=Q3}")
    lines.append("N 2160 1740 2190 1740 {lab=B1_CAND}")
    lines.append("C {devices/lab_wire.sym} 2190 1740 0 0 {name=l_mb1c_out lab=B1_CAND}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 2290 1740 0 0 {name=Xmux_b1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 2220 1720 2250 1720 {lab=GND}")
    lines.append("C {devices/lab_wire.sym} 2220 1720 2 0 {name=l_mb1_a0 lab=GND}")
    lines.append("N 2220 1760 2250 1760 {lab=B1_CAND}")
    lines.append("C {devices/lab_wire.sym} 2220 1760 2 0 {name=l_mb1_a1 lab=B1_CAND}")
    lines.append("N 2220 1800 2250 1800 {lab=ACTIVE_1}")
    lines.append("C {devices/lab_wire.sym} 2220 1800 2 0 {name=l_mb1_s lab=ACTIVE_1}")
    lines.append("N 2330 1740 2360 1740 {lab=B1}")
    lines.append("C {devices/lab_wire.sym} 2360 1740 0 0 {name=l_mb1_out lab=B1}")

    # --- BIT 0 SLICE (X=2460..3050) ---
    lines.append("T {Bit 0 Slice (LSB)} 2460 1670 0 0 0.28 0.28 {}")
    lines.append("""C {sky130_stdcells/dfrtp_1.sym} 2560 1740 0 0 {name=Xff_b0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 2440 1720 2470 1720 {lab=EOC}")
    lines.append("C {devices/lab_wire.sym} 2440 1720 2 0 {name=l_ffb0_clk lab=EOC}")
    lines.append("N 2440 1740 2470 1740 {lab=OUTN}")
    lines.append("C {devices/lab_wire.sym} 2440 1740 2 0 {name=l_ffb0_d lab=OUTN}")
    lines.append("N 2440 1760 2470 1760 {lab=RST_B}")
    lines.append("C {devices/lab_wire.sym} 2440 1760 2 0 {name=l_ffb0_rst lab=RST_B}")
    lines.append("N 2650 1720 2680 1720 {lab=B0_REG}")
    lines.append("C {devices/lab_wire.sym} 2680 1720 0 0 {name=l_ffb0_q lab=B0_REG}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 2820 1740 0 0 {name=Xmux_b0_cand
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 2750 1720 2780 1720 {lab=B0_REG}")
    lines.append("C {devices/lab_wire.sym} 2750 1720 2 0 {name=l_mb0c_a0 lab=B0_REG}")
    lines.append("N 2750 1760 2780 1760 {lab=V_dd}")
    lines.append("C {devices/lab_wire.sym} 2750 1760 2 0 {name=l_mb0c_a1 lab=V_dd}")
    lines.append("N 2750 1800 2780 1800 {lab=Q4}")
    lines.append("C {devices/lab_wire.sym} 2750 1800 2 0 {name=l_mb0c_s lab=Q4}")
    lines.append("N 2860 1740 2890 1740 {lab=B0_CAND}")
    lines.append("C {devices/lab_wire.sym} 2890 1740 0 0 {name=l_mb0c_out lab=B0_CAND}")

    lines.append("""C {sky130_stdcells/mux2_1.sym} 2990 1740 0 0 {name=Xmux_b0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}""")
    lines.append("N 2920 1720 2950 1720 {lab=GND}")
    lines.append("C {devices/lab_wire.sym} 2920 1720 2 0 {name=l_mb0_a0 lab=GND}")
    lines.append("N 2920 1760 2950 1760 {lab=B0_CAND}")
    lines.append("C {devices/lab_wire.sym} 2920 1760 2 0 {name=l_mb0_a1 lab=B0_CAND}")
    lines.append("N 2920 1800 2950 1800 {lab=ACTIVE_0}")
    lines.append("C {devices/lab_wire.sym} 2920 1800 2 0 {name=l_mb0_s lab=ACTIVE_0}")
    lines.append("N 3030 1740 3060 1740 {lab=B0}")
    lines.append("C {devices/lab_wire.sym} 3060 1740 0 0 {name=l_mb0_out lab=B0}")

    return "\n".join(lines) + "\n"

if __name__ == '__main__':
    content = make_sch()
    with open('/headless/ANN/testADC/myStuff/sar_adc_4bit_flat.sch', 'w') as f:
        f.write(content)
    print("Successfully generated /headless/ANN/testADC/myStuff/sar_adc_4bit_flat.sch")
