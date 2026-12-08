v {xschem version=3.4.8RC file_version=1.3}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=x1"
}
V {}
S {}
E {}
L 7 40 40 3260 40 {}
L 7 3260 40 3260 1960 {}
L 7 3260 1960 40 1960 {}
L 7 40 1960 40 40 {}
T {4-BIT CHARGE-REDISTRIBUTION SAR ADC (FLATTENED TOP-LEVEL)} 80 75 0 0 0.8 0.8 {}
T {Sky130A PDK | VDD=1.8V, VREF=0.9V, CLK=20MHz | All 4 Blocks Visible on One Canvas} 80 115 0 0 0.35 0.35 {}
L 7 70 160 340 160 {}
L 7 340 160 340 640 {}
L 7 340 640 70 640 {}
L 7 70 640 70 160 {}
T {TOP-LEVEL I/O PINS} 90 175 0 0 0.35 0.35 {}
C {devices/ipin.sym} 100 220 0 0 {name=p_V_in lab=V_in}
N 100 220 140 220 {lab=V_in}
C {devices/lab_wire.sym} 140 220 0 0 {name=l_p_V_in lab=V_in}
C {devices/ipin.sym} 100 270 0 0 {name=p_V_ref lab=V_ref}
N 100 270 140 270 {lab=V_ref}
C {devices/lab_wire.sym} 140 270 0 0 {name=l_p_V_ref lab=V_ref}
C {devices/ipin.sym} 100 320 0 0 {name=p_CLK_SYS lab=CLK_SYS}
N 100 320 140 320 {lab=CLK_SYS}
C {devices/lab_wire.sym} 140 320 0 0 {name=l_p_CLK_SYS lab=CLK_SYS}
C {devices/ipin.sym} 100 370 0 0 {name=p_RST lab=RST}
N 100 370 140 370 {lab=RST}
C {devices/lab_wire.sym} 140 370 0 0 {name=l_p_RST lab=RST}
C {devices/iopin.sym} 100 440 0 0 {name=p_V_dd lab=V_dd}
N 100 440 140 440 {lab=V_dd}
C {devices/lab_wire.sym} 140 440 0 0 {name=l_p_V_dd lab=V_dd}
C {devices/iopin.sym} 100 490 0 0 {name=p_GND lab=GND}
N 100 490 140 490 {lab=GND}
C {devices/lab_wire.sym} 140 490 0 0 {name=l_p_GND lab=GND}
N 210 220 260 220 {lab=EOC}
C {devices/lab_wire.sym} 210 220 2 0 {name=l_p_EOC lab=EOC}
C {devices/opin.sym} 260 220 0 0 {name=p_EOC lab=EOC}
N 210 270 260 270 {lab=B3}
C {devices/lab_wire.sym} 210 270 2 0 {name=l_p_B3 lab=B3}
C {devices/opin.sym} 260 270 0 0 {name=p_B3 lab=B3}
N 210 320 260 320 {lab=B2}
C {devices/lab_wire.sym} 210 320 2 0 {name=l_p_B2 lab=B2}
C {devices/opin.sym} 260 320 0 0 {name=p_B2 lab=B2}
N 210 370 260 370 {lab=B1}
C {devices/lab_wire.sym} 210 370 2 0 {name=l_p_B1 lab=B1}
C {devices/opin.sym} 260 370 0 0 {name=p_B1 lab=B1}
N 210 420 260 420 {lab=B0}
C {devices/lab_wire.sym} 210 420 2 0 {name=l_p_B0 lab=B0}
C {devices/opin.sym} 260 420 0 0 {name=p_B0 lab=B0}
N 210 490 260 490 {lab=V_dac}
C {devices/lab_wire.sym} 210 490 2 0 {name=l_p_V_dac lab=V_dac}
C {devices/opin.sym} 260 490 0 0 {name=p_V_dac lab=V_dac}
L 7 380 160 1000 160 {}
L 7 1000 160 1000 1080 {}
L 7 1000 1080 380 1080 {}
L 7 380 1080 380 160 {}
T {ZONE 1: SAMPLING SWITCH (tg_switch)} 400 180 0 0 0.45 0.45 {}
T {Top-Plate Sampling: Complementary NFET (W=1u) & PFET (W=2.5u)} 400 215 0 0 0.28 0.28 {}
T {Controlled by SAMPLE / SAMPLE_B | Connects V_in to V_dac} 400 240 0 0 0.25 0.25 {}
C {sky130_fd_pr/nfet_01v8.sym} 680 420 0 0 {name=M_TG_N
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
}
C {sky130_fd_pr/pfet_01v8.sym} 680 640 0 0 {name=M_TG_P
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
}
N 700 350 700 390 {lab=V_in}
C {devices/lab_wire.sym} 700 350 1 0 {name=l_tg_vin1 lab=V_in}
N 580 420 660 420 {lab=SAMPLE}
C {devices/lab_wire.sym} 580 420 2 0 {name=l_tg_sample lab=SAMPLE}
N 700 450 700 490 {lab=V_dac}
C {devices/lab_wire.sym} 700 490 3 0 {name=l_tg_vdac1 lab=V_dac}
N 700 420 780 420 {lab=GND}
C {devices/lab_wire.sym} 780 420 0 0 {name=l_tg_gnd lab=GND}
N 700 570 700 610 {lab=V_in}
C {devices/lab_wire.sym} 700 570 1 0 {name=l_tg_vin2 lab=V_in}
N 580 640 660 640 {lab=SAMPLE_B}
C {devices/lab_wire.sym} 580 640 2 0 {name=l_tg_sampleb lab=SAMPLE_B}
N 700 670 700 710 {lab=V_dac}
C {devices/lab_wire.sym} 700 710 3 0 {name=l_tg_vdac2 lab=V_dac}
N 700 640 780 640 {lab=V_dd}
C {devices/lab_wire.sym} 780 640 0 0 {name=l_tg_vdd lab=V_dd}
L 7 1040 160 2060 160 {}
L 7 2060 160 2060 1080 {}
L 7 2060 1080 1040 1080 {}
L 7 1040 1080 1040 160 {}
T {ZONE 2: 4-BIT BINARY-WEIGHTED CDAC (cdac_4bit)} 1060 180 0 0 0.45 0.45 {}
T {Binary Capacitors: 8C, 4C, 2C, 1C, 1C dummy (Unit C=100fF) | MIM m3_1} 1060 215 0 0 0.28 0.28 {}
T {Bottom plates driven between 0V and 1.8V by standard-cell buf_2} 1060 240 0 0 0.25 0.25 {}
N 1110 360 1920 360 {lab=V_dac}
C {devices/lab_wire.sym} 1110 360 2 0 {name=l_cdac_vdac_top lab=V_dac}
N 1200 360 1200 430 {lab=V_dac}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1200 460 0 0 {name=C3
model=cap_mim_m3_1
W=10
L=5
MF=8
m=8
spiceprefix=X
}
N 1200 490 1200 530 {lab=B3_DRV}
C {devices/lab_wire.sym} 1200 530 3 0 {name=l_bot_C3 lab=B3_DRV}
N 1380 360 1380 430 {lab=V_dac}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1380 460 0 0 {name=C2
model=cap_mim_m3_1
W=10
L=5
MF=4
m=4
spiceprefix=X
}
N 1380 490 1380 530 {lab=B2_DRV}
C {devices/lab_wire.sym} 1380 530 3 0 {name=l_bot_C2 lab=B2_DRV}
N 1560 360 1560 430 {lab=V_dac}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1560 460 0 0 {name=C1
model=cap_mim_m3_1
W=10
L=5
MF=2
m=2
spiceprefix=X
}
N 1560 490 1560 530 {lab=B1_DRV}
C {devices/lab_wire.sym} 1560 530 3 0 {name=l_bot_C1 lab=B1_DRV}
N 1740 360 1740 430 {lab=V_dac}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1740 460 0 0 {name=C0
model=cap_mim_m3_1
W=10
L=5
MF=1
m=1
spiceprefix=X
}
N 1740 490 1740 530 {lab=B0_DRV}
C {devices/lab_wire.sym} 1740 530 3 0 {name=l_bot_C0 lab=B0_DRV}
N 1920 360 1920 430 {lab=V_dac}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1920 460 0 0 {name=C_dummy
model=cap_mim_m3_1
W=10
L=5
MF=1
m=1
spiceprefix=X
}
N 1920 490 1920 530 {lab=GND}
C {devices/lab_wire.sym} 1920 530 3 0 {name=l_bot_C_dummy lab=GND}
C {sky130_stdcells/buf_2.sym} 1200 700 0 0 {name=Xbuf3
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1130 700 1160 700 {lab=B3}
C {devices/lab_wire.sym} 1130 700 2 0 {name=l_drvin_Xbuf3 lab=B3}
N 1240 700 1270 700 {lab=B3_DRV}
C {devices/lab_wire.sym} 1270 700 0 0 {name=l_drvout_Xbuf3 lab=B3_DRV}
C {sky130_stdcells/buf_2.sym} 1380 700 0 0 {name=Xbuf2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1310 700 1340 700 {lab=B2}
C {devices/lab_wire.sym} 1310 700 2 0 {name=l_drvin_Xbuf2 lab=B2}
N 1420 700 1450 700 {lab=B2_DRV}
C {devices/lab_wire.sym} 1450 700 0 0 {name=l_drvout_Xbuf2 lab=B2_DRV}
C {sky130_stdcells/buf_2.sym} 1560 700 0 0 {name=Xbuf1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1490 700 1520 700 {lab=B1}
C {devices/lab_wire.sym} 1490 700 2 0 {name=l_drvin_Xbuf1 lab=B1}
N 1600 700 1630 700 {lab=B1_DRV}
C {devices/lab_wire.sym} 1630 700 0 0 {name=l_drvout_Xbuf1 lab=B1_DRV}
C {sky130_stdcells/buf_2.sym} 1740 700 0 0 {name=Xbuf0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1670 700 1700 700 {lab=B0}
C {devices/lab_wire.sym} 1670 700 2 0 {name=l_drvin_Xbuf0 lab=B0}
N 1780 700 1810 700 {lab=B0_DRV}
C {devices/lab_wire.sym} 1810 700 0 0 {name=l_drvout_Xbuf0 lab=B0_DRV}
L 7 2100 160 3220 160 {}
L 7 3220 160 3220 1080 {}
L 7 3220 1080 2100 1080 {}
L 7 2100 1080 2100 160 {}
T {ZONE 3: STRONGARM DYNAMIC COMPARATOR (comparator_strongarm)} 2120 180 0 0 0.45 0.45 {}
T {VIP=V_dac, VIN=V_ref(0.9V), Clocked by CLK_COMP | Outputs OUTP & OUTN} 2120 215 0 0 0.28 0.28 {}
T {OUTN -> COMP_OUT: If V_dac > V_ref -> OUTN=0 (clear bit); If V_dac < V_ref -> OUTN=1 (keep bit)} 2120 240 0 0 0.25 0.25 {}
C {sky130_fd_pr/nfet_01v8.sym} 2700 940 0 0 {name=M0_comp
W=8
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 2500 760 0 0 {name=M1_comp
W=4
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 2900 760 0 0 {name=M2_comp
W=4
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 2500 560 0 0 {name=M3_comp
W=3
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 2900 560 0 0 {name=M4_comp
W=3
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet_01v8.sym} 2500 360 0 0 {name=M5_comp
W=6
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet_01v8.sym} 2900 360 0 0 {name=M6_comp
W=6
L=0.15
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet_01v8.sym} 2300 360 0 0 {name=M7_comp
W=2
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
}
C {sky130_fd_pr/pfet_01v8.sym} 3100 360 0 0 {name=M8_comp
W=2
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
}
C {sky130_fd_pr/pfet_01v8.sym} 2300 560 0 0 {name=M9_comp
W=2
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
}
C {sky130_fd_pr/pfet_01v8.sym} 3100 560 0 0 {name=M10_comp
W=2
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
}
N 2720 880 2720 910 {lab=S_tail}
C {devices/lab_wire.sym} 2720 880 1 0 {name=l_comp_1 lab=S_tail}
N 2650 940 2680 940 {lab=CLK_COMP}
C {devices/lab_wire.sym} 2650 940 0 0 {name=l_comp_2 lab=CLK_COMP}
N 2720 970 2720 1000 {lab=GND}
C {devices/lab_wire.sym} 2720 1000 3 0 {name=l_comp_3 lab=GND}
N 2720 940 2750 940 {lab=GND}
C {devices/lab_wire.sym} 2750 940 2 0 {name=l_comp_4 lab=GND}
N 2520 700 2520 730 {lab=D1}
C {devices/lab_wire.sym} 2520 700 1 0 {name=l_comp_5 lab=D1}
N 2440 760 2480 760 {lab=V_dac}
C {devices/lab_wire.sym} 2440 760 0 0 {name=l_comp_6 lab=V_dac}
N 2520 790 2520 820 {lab=S_tail}
C {devices/lab_wire.sym} 2520 820 3 0 {name=l_comp_7 lab=S_tail}
N 2520 760 2550 760 {lab=GND}
C {devices/lab_wire.sym} 2550 760 2 0 {name=l_comp_8 lab=GND}
N 2920 700 2920 730 {lab=D2}
C {devices/lab_wire.sym} 2920 700 1 0 {name=l_comp_9 lab=D2}
N 2840 760 2880 760 {lab=V_ref}
C {devices/lab_wire.sym} 2840 760 0 0 {name=l_comp_10 lab=V_ref}
N 2920 790 2920 820 {lab=S_tail}
C {devices/lab_wire.sym} 2920 820 3 0 {name=l_comp_11 lab=S_tail}
N 2920 760 2950 760 {lab=GND}
C {devices/lab_wire.sym} 2950 760 2 0 {name=l_comp_12 lab=GND}
N 2520 500 2520 530 {lab=OUTN}
C {devices/lab_wire.sym} 2520 500 1 0 {name=l_comp_13 lab=OUTN}
N 2450 560 2480 560 {lab=OUTP}
C {devices/lab_wire.sym} 2450 560 0 0 {name=l_comp_14 lab=OUTP}
N 2520 590 2520 620 {lab=D1}
C {devices/lab_wire.sym} 2520 620 3 0 {name=l_comp_15 lab=D1}
N 2520 560 2550 560 {lab=GND}
C {devices/lab_wire.sym} 2550 560 2 0 {name=l_comp_16 lab=GND}
N 2920 500 2920 530 {lab=OUTP}
C {devices/lab_wire.sym} 2920 500 1 0 {name=l_comp_17 lab=OUTP}
N 2850 560 2880 560 {lab=OUTN}
C {devices/lab_wire.sym} 2850 560 0 0 {name=l_comp_18 lab=OUTN}
N 2920 590 2920 620 {lab=D2}
C {devices/lab_wire.sym} 2920 620 3 0 {name=l_comp_19 lab=D2}
N 2920 560 2950 560 {lab=GND}
C {devices/lab_wire.sym} 2950 560 2 0 {name=l_comp_20 lab=GND}
N 2520 300 2520 330 {lab=V_dd}
C {devices/lab_wire.sym} 2520 300 1 0 {name=l_comp_21 lab=V_dd}
N 2520 390 2520 420 {lab=OUTN}
C {devices/lab_wire.sym} 2520 420 3 0 {name=l_comp_22 lab=OUTN}
N 2450 360 2480 360 {lab=OUTP}
C {devices/lab_wire.sym} 2450 360 0 0 {name=l_comp_23 lab=OUTP}
N 2520 360 2550 360 {lab=V_dd}
C {devices/lab_wire.sym} 2550 360 2 0 {name=l_comp_24 lab=V_dd}
N 2920 300 2920 330 {lab=V_dd}
C {devices/lab_wire.sym} 2920 300 1 0 {name=l_comp_25 lab=V_dd}
N 2920 390 2920 420 {lab=OUTP}
C {devices/lab_wire.sym} 2920 420 3 0 {name=l_comp_26 lab=OUTP}
N 2850 360 2880 360 {lab=OUTN}
C {devices/lab_wire.sym} 2850 360 0 0 {name=l_comp_27 lab=OUTN}
N 2920 360 2950 360 {lab=V_dd}
C {devices/lab_wire.sym} 2950 360 2 0 {name=l_comp_28 lab=V_dd}
N 2320 300 2320 330 {lab=V_dd}
C {devices/lab_wire.sym} 2320 300 1 0 {name=l_comp_29 lab=V_dd}
N 2320 390 2320 420 {lab=OUTN}
C {devices/lab_wire.sym} 2320 420 3 0 {name=l_comp_30 lab=OUTN}
N 2250 360 2280 360 {lab=CLK_COMP}
C {devices/lab_wire.sym} 2250 360 0 0 {name=l_comp_31 lab=CLK_COMP}
N 2320 360 2350 360 {lab=V_dd}
C {devices/lab_wire.sym} 2350 360 2 0 {name=l_comp_32 lab=V_dd}
N 3120 300 3120 330 {lab=V_dd}
C {devices/lab_wire.sym} 3120 300 1 0 {name=l_comp_33 lab=V_dd}
N 3120 390 3120 420 {lab=OUTP}
C {devices/lab_wire.sym} 3120 420 3 0 {name=l_comp_34 lab=OUTP}
N 3050 360 3080 360 {lab=CLK_COMP}
C {devices/lab_wire.sym} 3050 360 0 0 {name=l_comp_35 lab=CLK_COMP}
N 3120 360 3150 360 {lab=V_dd}
C {devices/lab_wire.sym} 3150 360 2 0 {name=l_comp_36 lab=V_dd}
N 2320 500 2320 530 {lab=V_dd}
C {devices/lab_wire.sym} 2320 500 1 0 {name=l_comp_37 lab=V_dd}
N 2320 590 2320 620 {lab=D1}
C {devices/lab_wire.sym} 2320 620 3 0 {name=l_comp_38 lab=D1}
N 2250 560 2280 560 {lab=CLK_COMP}
C {devices/lab_wire.sym} 2250 560 0 0 {name=l_comp_39 lab=CLK_COMP}
N 2320 560 2350 560 {lab=V_dd}
C {devices/lab_wire.sym} 2350 560 2 0 {name=l_comp_40 lab=V_dd}
N 3120 500 3120 530 {lab=V_dd}
C {devices/lab_wire.sym} 3120 500 1 0 {name=l_comp_41 lab=V_dd}
N 3120 590 3120 620 {lab=D2}
C {devices/lab_wire.sym} 3120 620 3 0 {name=l_comp_42 lab=D2}
N 3050 560 3080 560 {lab=CLK_COMP}
C {devices/lab_wire.sym} 3050 560 0 0 {name=l_comp_43 lab=CLK_COMP}
N 3120 560 3150 560 {lab=V_dd}
C {devices/lab_wire.sym} 3150 560 2 0 {name=l_comp_44 lab=V_dd}
N 2960 420 3000 420 {lab=OUTP}
C {devices/lab_wire.sym} 3000 420 0 0 {name=l_comp_outp lab=OUTP}
N 2560 420 2600 420 {lab=OUTN}
C {devices/lab_wire.sym} 2560 420 2 0 {name=l_comp_outn lab=OUTN}
L 7 380 1120 3220 1120 {}
L 7 3220 1120 3220 1920 {}
L 7 3220 1920 380 1920 {}
L 7 380 1920 380 1120 {}
T {ZONE 4: SAR CONTROL LOGIC (sar_logic_4bit)} 400 1140 0 0 0.45 0.45 {}
T {Standard Cells (sky130_fd_sc_hd): 6-State Ring Counter, CLK_COMP Gating, and 4-Bit SAR Code Register} 400 1175 0 0 0.28 0.28 {}
T {Mid-Scale Init: SAMPLE forces B3=1, B2=0, B1=0, B0=0 | Q-clocked flip-flops hold decisions glitch-free} 400 1200 0 0 0.25 0.25 {}
T {Clocks & Reset} 440 1245 0 0 0.3 0.3 {}
C {sky130_stdcells/inv_1.sym} 500 1290 0 0 {name=Xinv_rst
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 440 1290 460 1290 {lab=RST}
C {devices/lab_wire.sym} 440 1290 2 0 {name=l_rst_in lab=RST}
N 540 1290 560 1290 {lab=RST_B}
C {devices/lab_wire.sym} 560 1290 0 0 {name=l_rst_b lab=RST_B}
C {sky130_stdcells/inv_1.sym} 660 1290 0 0 {name=Xinv_clk
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 600 1290 620 1290 {lab=CLK_SYS}
C {devices/lab_wire.sym} 600 1290 2 0 {name=l_clksys_in lab=CLK_SYS}
N 700 1290 720 1290 {lab=CLK_B}
C {devices/lab_wire.sym} 720 1290 0 0 {name=l_clk_b lab=CLK_B}
T {6-State Ring Counter (SAMPLE, Q1, Q2, Q3, Q4, EOC)} 820 1245 0 0 0.3 0.3 {}
C {sky130_stdcells/inv_1.sym} 800 1290 0 0 {name=Xinv_q5
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 740 1290 760 1290 {lab=EOC}
C {devices/lab_wire.sym} 740 1290 2 0 {name=l_q5_in lab=EOC}
N 840 1290 860 1290 {lab=Q5_B}
C {devices/lab_wire.sym} 860 1290 0 0 {name=l_q5_b lab=Q5_B}
C {sky130_stdcells/dfrtp_1.sym} 960 1290 0 0 {name=Xff0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 840 1270 870 1270 {lab=CLK_SYS}
C {devices/lab_wire.sym} 840 1270 2 0 {name=l_ff0_clk lab=CLK_SYS}
N 840 1290 870 1290 {lab=Q5_B}
C {devices/lab_wire.sym} 840 1290 2 0 {name=l_ff0_d lab=Q5_B}
N 840 1310 870 1310 {lab=RST_B}
C {devices/lab_wire.sym} 840 1310 2 0 {name=l_ff0_rst lab=RST_B}
N 1050 1270 1080 1270 {lab=SAMPLE_B}
C {devices/lab_wire.sym} 1080 1270 0 0 {name=l_ff0_q lab=SAMPLE_B}
C {sky130_stdcells/inv_1.sym} 1160 1270 0 0 {name=Xinv_q0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1100 1270 1120 1270 {lab=SAMPLE_B}
C {devices/lab_wire.sym} 1100 1270 2 0 {name=l_q0_in lab=SAMPLE_B}
N 1200 1270 1230 1270 {lab=SAMPLE}
C {devices/lab_wire.sym} 1230 1270 0 0 {name=l_q0_out lab=SAMPLE}
C {sky130_stdcells/dfrtp_1.sym} 1400 1290 0 0 {name=Xff1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1270 1270 1310 1270 {lab=CLK_SYS}
C {devices/lab_wire.sym} 1270 1270 2 0 {name=l_clk_Xff1 lab=CLK_SYS}
N 1270 1290 1310 1290 {lab=SAMPLE}
C {devices/lab_wire.sym} 1270 1290 2 0 {name=l_d_Xff1 lab=SAMPLE}
N 1270 1310 1310 1310 {lab=RST_B}
C {devices/lab_wire.sym} 1270 1310 2 0 {name=l_rst_Xff1 lab=RST_B}
N 1490 1270 1530 1270 {lab=Q1}
C {devices/lab_wire.sym} 1530 1270 0 0 {name=l_q_Xff1 lab=Q1}
C {sky130_stdcells/dfrtp_1.sym} 1750 1290 0 0 {name=Xff2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1620 1270 1660 1270 {lab=CLK_SYS}
C {devices/lab_wire.sym} 1620 1270 2 0 {name=l_clk_Xff2 lab=CLK_SYS}
N 1620 1290 1660 1290 {lab=Q1}
C {devices/lab_wire.sym} 1620 1290 2 0 {name=l_d_Xff2 lab=Q1}
N 1620 1310 1660 1310 {lab=RST_B}
C {devices/lab_wire.sym} 1620 1310 2 0 {name=l_rst_Xff2 lab=RST_B}
N 1840 1270 1880 1270 {lab=Q2}
C {devices/lab_wire.sym} 1880 1270 0 0 {name=l_q_Xff2 lab=Q2}
C {sky130_stdcells/dfrtp_1.sym} 2100 1290 0 0 {name=Xff3
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1970 1270 2010 1270 {lab=CLK_SYS}
C {devices/lab_wire.sym} 1970 1270 2 0 {name=l_clk_Xff3 lab=CLK_SYS}
N 1970 1290 2010 1290 {lab=Q2}
C {devices/lab_wire.sym} 1970 1290 2 0 {name=l_d_Xff3 lab=Q2}
N 1970 1310 2010 1310 {lab=RST_B}
C {devices/lab_wire.sym} 1970 1310 2 0 {name=l_rst_Xff3 lab=RST_B}
N 2190 1270 2230 1270 {lab=Q3}
C {devices/lab_wire.sym} 2230 1270 0 0 {name=l_q_Xff3 lab=Q3}
C {sky130_stdcells/dfrtp_1.sym} 2450 1290 0 0 {name=Xff4
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2320 1270 2360 1270 {lab=CLK_SYS}
C {devices/lab_wire.sym} 2320 1270 2 0 {name=l_clk_Xff4 lab=CLK_SYS}
N 2320 1290 2360 1290 {lab=Q3}
C {devices/lab_wire.sym} 2320 1290 2 0 {name=l_d_Xff4 lab=Q3}
N 2320 1310 2360 1310 {lab=RST_B}
C {devices/lab_wire.sym} 2320 1310 2 0 {name=l_rst_Xff4 lab=RST_B}
N 2540 1270 2580 1270 {lab=Q4}
C {devices/lab_wire.sym} 2580 1270 0 0 {name=l_q_Xff4 lab=Q4}
C {sky130_stdcells/dfrtp_1.sym} 2800 1290 0 0 {name=Xff5
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2670 1270 2710 1270 {lab=CLK_SYS}
C {devices/lab_wire.sym} 2670 1270 2 0 {name=l_clk_Xff5 lab=CLK_SYS}
N 2670 1290 2710 1290 {lab=Q4}
C {devices/lab_wire.sym} 2670 1290 2 0 {name=l_d_Xff5 lab=Q4}
N 2670 1310 2710 1310 {lab=RST_B}
C {devices/lab_wire.sym} 2670 1310 2 0 {name=l_rst_Xff5 lab=RST_B}
N 2890 1270 2930 1270 {lab=EOC}
C {devices/lab_wire.sym} 2930 1270 0 0 {name=l_q_Xff5 lab=EOC}
T {Comparator Clock Gating & Timing Logic} 440 1410 0 0 0.3 0.3 {}
C {sky130_stdcells/nor2_1.sym} 540 1470 0 0 {name=Xnor_q0_q5
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 450 1450 480 1450 {lab=SAMPLE}
C {devices/lab_wire.sym} 450 1450 2 0 {name=l_norq_sample lab=SAMPLE}
N 450 1490 480 1490 {lab=EOC}
C {devices/lab_wire.sym} 450 1490 2 0 {name=l_norq_eoc lab=EOC}
N 600 1470 630 1470 {lab=NOT_Q0_OR_Q5}
C {devices/lab_wire.sym} 630 1470 0 0 {name=l_norq_out lab=NOT_Q0_OR_Q5}
C {sky130_stdcells/mux2_1.sym} 770 1470 0 0 {name=Xmux_clk_comp
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 700 1450 730 1450 {lab=GND}
C {devices/lab_wire.sym} 700 1450 2 0 {name=l_mclk_gnd lab=GND}
N 700 1490 730 1490 {lab=CLK_B}
C {devices/lab_wire.sym} 700 1490 2 0 {name=l_mclk_clkb lab=CLK_B}
N 700 1530 730 1530 {lab=NOT_Q0_OR_Q5}
C {devices/lab_wire.sym} 700 1530 2 0 {name=l_mclk_s lab=NOT_Q0_OR_Q5}
N 810 1470 840 1470 {lab=CLK_COMP}
C {devices/lab_wire.sym} 840 1470 0 0 {name=l_mclk_out lab=CLK_COMP}
C {sky130_stdcells/or2_1.sym} 1040 1470 0 0 {name=Xor_sample_q1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 950 1450 980 1450 {lab=SAMPLE}
C {devices/lab_wire.sym} 950 1450 2 0 {name=l_orsq_s lab=SAMPLE}
N 950 1490 980 1490 {lab=Q1}
C {devices/lab_wire.sym} 950 1490 2 0 {name=l_orsq_q1 lab=Q1}
N 1100 1470 1130 1470 {lab=SAMPLE_OR_Q1}
C {devices/lab_wire.sym} 1130 1470 0 0 {name=l_orsq_out lab=SAMPLE_OR_Q1}
C {sky130_stdcells/inv_1.sym} 1270 1470 0 0 {name=Xinv_active2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1200 1470 1230 1470 {lab=SAMPLE_OR_Q1}
C {devices/lab_wire.sym} 1200 1470 2 0 {name=l_inva2_in lab=SAMPLE_OR_Q1}
N 1310 1470 1340 1470 {lab=ACTIVE_2}
C {devices/lab_wire.sym} 1340 1470 0 0 {name=l_inva2_out lab=ACTIVE_2}
C {sky130_stdcells/nor2_1.sym} 1540 1470 0 0 {name=Xnor_active1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1450 1450 1480 1450 {lab=SAMPLE_OR_Q1}
C {devices/lab_wire.sym} 1450 1450 2 0 {name=l_nora1_sq lab=SAMPLE_OR_Q1}
N 1450 1490 1480 1490 {lab=Q2}
C {devices/lab_wire.sym} 1450 1490 2 0 {name=l_nora1_q2 lab=Q2}
N 1600 1470 1630 1470 {lab=ACTIVE_1}
C {devices/lab_wire.sym} 1630 1470 0 0 {name=l_nora1_out lab=ACTIVE_1}
C {sky130_stdcells/or2_1.sym} 1820 1470 0 0 {name=Xor_active0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1730 1450 1760 1450 {lab=Q4}
C {devices/lab_wire.sym} 1730 1450 2 0 {name=l_ora0_q4 lab=Q4}
N 1730 1490 1760 1490 {lab=EOC}
C {devices/lab_wire.sym} 1730 1490 2 0 {name=l_ora0_eoc lab=EOC}
N 1880 1470 1910 1470 {lab=ACTIVE_0}
C {devices/lab_wire.sym} 1910 1470 0 0 {name=l_ora0_out lab=ACTIVE_0}
T {4-Bit SAR Register & Output Slices (Bit 3, Bit 2, Bit 1, Bit 0)} 420 1640 0 0 0.35 0.35 {}
T {Bit 3 Slice (MSB)} 480 1670 0 0 0.28 0.28 {}
C {sky130_stdcells/dfrtp_1.sym} 580 1740 0 0 {name=Xff_b3
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 460 1720 490 1720 {lab=Q2}
C {devices/lab_wire.sym} 460 1720 2 0 {name=l_ffb3_clk lab=Q2}
N 460 1740 490 1740 {lab=OUTN}
C {devices/lab_wire.sym} 460 1740 2 0 {name=l_ffb3_d lab=OUTN}
N 460 1760 490 1760 {lab=RST_B}
C {devices/lab_wire.sym} 460 1760 2 0 {name=l_ffb3_rst lab=RST_B}
N 670 1720 700 1720 {lab=B3_REG}
C {devices/lab_wire.sym} 700 1720 0 0 {name=l_ffb3_q lab=B3_REG}
C {sky130_stdcells/mux2_1.sym} 840 1740 0 0 {name=Xmux_b3
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 770 1720 800 1720 {lab=B3_REG}
C {devices/lab_wire.sym} 770 1720 2 0 {name=l_mb3_a0 lab=B3_REG}
N 770 1760 800 1760 {lab=V_dd}
C {devices/lab_wire.sym} 770 1760 2 0 {name=l_mb3_a1 lab=V_dd}
N 770 1800 800 1800 {lab=SAMPLE_OR_Q1}
C {devices/lab_wire.sym} 770 1800 2 0 {name=l_mb3_s lab=SAMPLE_OR_Q1}
N 880 1740 910 1740 {lab=B3}
C {devices/lab_wire.sym} 910 1740 0 0 {name=l_mb3_out lab=B3}
T {Bit 2 Slice} 1060 1670 0 0 0.28 0.28 {}
C {sky130_stdcells/dfrtp_1.sym} 1160 1740 0 0 {name=Xff_b2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1040 1720 1070 1720 {lab=Q3}
C {devices/lab_wire.sym} 1040 1720 2 0 {name=l_ffb2_clk lab=Q3}
N 1040 1740 1070 1740 {lab=OUTN}
C {devices/lab_wire.sym} 1040 1740 2 0 {name=l_ffb2_d lab=OUTN}
N 1040 1760 1070 1760 {lab=RST_B}
C {devices/lab_wire.sym} 1040 1760 2 0 {name=l_ffb2_rst lab=RST_B}
N 1250 1720 1280 1720 {lab=B2_REG}
C {devices/lab_wire.sym} 1280 1720 0 0 {name=l_ffb2_q lab=B2_REG}
C {sky130_stdcells/mux2_1.sym} 1420 1740 0 0 {name=Xmux_b2_cand
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1350 1720 1380 1720 {lab=B2_REG}
C {devices/lab_wire.sym} 1350 1720 2 0 {name=l_mb2c_a0 lab=B2_REG}
N 1350 1760 1380 1760 {lab=V_dd}
C {devices/lab_wire.sym} 1350 1760 2 0 {name=l_mb2c_a1 lab=V_dd}
N 1350 1800 1380 1800 {lab=Q2}
C {devices/lab_wire.sym} 1350 1800 2 0 {name=l_mb2c_s lab=Q2}
N 1460 1740 1490 1740 {lab=B2_CAND}
C {devices/lab_wire.sym} 1490 1740 0 0 {name=l_mb2c_out lab=B2_CAND}
C {sky130_stdcells/mux2_1.sym} 1590 1740 0 0 {name=Xmux_b2
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1520 1720 1550 1720 {lab=GND}
C {devices/lab_wire.sym} 1520 1720 2 0 {name=l_mb2_a0 lab=GND}
N 1520 1760 1550 1760 {lab=B2_CAND}
C {devices/lab_wire.sym} 1520 1760 2 0 {name=l_mb2_a1 lab=B2_CAND}
N 1520 1800 1550 1800 {lab=ACTIVE_2}
C {devices/lab_wire.sym} 1520 1800 2 0 {name=l_mb2_s lab=ACTIVE_2}
N 1630 1740 1660 1740 {lab=B2}
C {devices/lab_wire.sym} 1660 1740 0 0 {name=l_mb2_out lab=B2}
T {Bit 1 Slice} 1760 1670 0 0 0.28 0.28 {}
C {sky130_stdcells/dfrtp_1.sym} 1860 1740 0 0 {name=Xff_b1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 1740 1720 1770 1720 {lab=Q4}
C {devices/lab_wire.sym} 1740 1720 2 0 {name=l_ffb1_clk lab=Q4}
N 1740 1740 1770 1740 {lab=OUTN}
C {devices/lab_wire.sym} 1740 1740 2 0 {name=l_ffb1_d lab=OUTN}
N 1740 1760 1770 1760 {lab=RST_B}
C {devices/lab_wire.sym} 1740 1760 2 0 {name=l_ffb1_rst lab=RST_B}
N 1950 1720 1980 1720 {lab=B1_REG}
C {devices/lab_wire.sym} 1980 1720 0 0 {name=l_ffb1_q lab=B1_REG}
C {sky130_stdcells/mux2_1.sym} 2120 1740 0 0 {name=Xmux_b1_cand
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2050 1720 2080 1720 {lab=B1_REG}
C {devices/lab_wire.sym} 2050 1720 2 0 {name=l_mb1c_a0 lab=B1_REG}
N 2050 1760 2080 1760 {lab=V_dd}
C {devices/lab_wire.sym} 2050 1760 2 0 {name=l_mb1c_a1 lab=V_dd}
N 2050 1800 2080 1800 {lab=Q3}
C {devices/lab_wire.sym} 2050 1800 2 0 {name=l_mb1c_s lab=Q3}
N 2160 1740 2190 1740 {lab=B1_CAND}
C {devices/lab_wire.sym} 2190 1740 0 0 {name=l_mb1c_out lab=B1_CAND}
C {sky130_stdcells/mux2_1.sym} 2290 1740 0 0 {name=Xmux_b1
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2220 1720 2250 1720 {lab=GND}
C {devices/lab_wire.sym} 2220 1720 2 0 {name=l_mb1_a0 lab=GND}
N 2220 1760 2250 1760 {lab=B1_CAND}
C {devices/lab_wire.sym} 2220 1760 2 0 {name=l_mb1_a1 lab=B1_CAND}
N 2220 1800 2250 1800 {lab=ACTIVE_1}
C {devices/lab_wire.sym} 2220 1800 2 0 {name=l_mb1_s lab=ACTIVE_1}
N 2330 1740 2360 1740 {lab=B1}
C {devices/lab_wire.sym} 2360 1740 0 0 {name=l_mb1_out lab=B1}
T {Bit 0 Slice (LSB)} 2460 1670 0 0 0.28 0.28 {}
C {sky130_stdcells/dfrtp_1.sym} 2560 1740 0 0 {name=Xff_b0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2440 1720 2470 1720 {lab=EOC}
C {devices/lab_wire.sym} 2440 1720 2 0 {name=l_ffb0_clk lab=EOC}
N 2440 1740 2470 1740 {lab=OUTN}
C {devices/lab_wire.sym} 2440 1740 2 0 {name=l_ffb0_d lab=OUTN}
N 2440 1760 2470 1760 {lab=RST_B}
C {devices/lab_wire.sym} 2440 1760 2 0 {name=l_ffb0_rst lab=RST_B}
N 2650 1720 2680 1720 {lab=B0_REG}
C {devices/lab_wire.sym} 2680 1720 0 0 {name=l_ffb0_q lab=B0_REG}
C {sky130_stdcells/mux2_1.sym} 2820 1740 0 0 {name=Xmux_b0_cand
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2750 1720 2780 1720 {lab=B0_REG}
C {devices/lab_wire.sym} 2750 1720 2 0 {name=l_mb0c_a0 lab=B0_REG}
N 2750 1760 2780 1760 {lab=V_dd}
C {devices/lab_wire.sym} 2750 1760 2 0 {name=l_mb0c_a1 lab=V_dd}
N 2750 1800 2780 1800 {lab=Q4}
C {devices/lab_wire.sym} 2750 1800 2 0 {name=l_mb0c_s lab=Q4}
N 2860 1740 2890 1740 {lab=B0_CAND}
C {devices/lab_wire.sym} 2890 1740 0 0 {name=l_mb0c_out lab=B0_CAND}
C {sky130_stdcells/mux2_1.sym} 2990 1740 0 0 {name=Xmux_b0
VGND=GND
VNB=GND
VPB=V_dd
VPWR=V_dd
prefix=sky130_fd_sc_hd__
}
N 2920 1720 2950 1720 {lab=GND}
C {devices/lab_wire.sym} 2920 1720 2 0 {name=l_mb0_a0 lab=GND}
N 2920 1760 2950 1760 {lab=B0_CAND}
C {devices/lab_wire.sym} 2920 1760 2 0 {name=l_mb0_a1 lab=B0_CAND}
N 2920 1800 2950 1800 {lab=ACTIVE_0}
C {devices/lab_wire.sym} 2920 1800 2 0 {name=l_mb0_s lab=ACTIVE_0}
N 3030 1740 3060 1740 {lab=B0}
C {devices/lab_wire.sym} 3060 1740 0 0 {name=l_mb0_out lab=B0}
