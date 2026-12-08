v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {vin}
F {}
E {}
L 4 -870 -420 1030 -420 {dash=3}
L 4 1030 -420 1030 200 {dash=3}
L 4 -870 200 1030 200 {dash=3}
L 4 -870 -420 -870 200 {dash=3}
L 4 1020 200 1020 820 {dash=3}
L 4 -130 820 1020 820 {}
L 4 -130 200 -130 820 {dash=3}
B 2 -1340 430 -540 830 {flags=graph
y1=0
y2=2
ypos1=0
ypos2=2
divy=5
subdivy=1
unity=1
x1=-5e-07
x2=9.5e-06
divx=5
subdivx=1
xlabmag=1.0
ylabmag=1.0
legendmag=1.0
node="vin
"
color=7
dataset=-1
unitx=1
logx=0
logy=0
}
B 2 -1840 -40 -1040 360 {flags=graph
y1=0
y2=2
ypos1=0
ypos2=2
divy=5
subdivy=1
unity=1
x1=0
x2=10e-6
divx=5
subdivx=1
xlabmag=1.0
ylabmag=1.0
legendmag=1.0
node="vx
vss
"
color="8 9"
dataset=-1
unitx=1
logx=0
logy=0
}
T {Block 1: 10 MHz Non-Overlapping Clock Generator (non_overlap_clk)} -830 -385 0 0 0.42 0.42 {font=Sans style=bold}
T {Cross-coupled NAND2 + 6-stage L=0.95 um delay chain -> t_nov = 2.92 ns (Gate: 2-5 ns)} -830 -342 0 0 0.28 0.28 {layer=4}
T {Block 3: Switched-Capacitor MIM Filter Core (sc_core)} -90 212 0 0 0.38 0.38 {font=Sans style=bold}
T {C1 = 100 fF (1x 4.85x9.85 um MIM) | C2 = 800 fF (8x unit MIM) | W/2 Dummy Charge Cancellation} -90 250 0 0 0.25 0.25 {layer=4}
N -790 20 -750 20 {lab=CLK}
N -750 20 -718 20 {lab=CLK}
N -582 20 -550 20 {lab=#net1}
N -750 -230 -750 20 {lab=CLK}
N -750 -230 -535 -230 {lab=CLK}
N -550 20 -550 70 {lab=#net1}
N -550 70 -535 70 {lab=#net1}
N -385 -210 -368 -210 {lab=#net2}
N -385 50 -368 50 {lab=#net3}
N -232 -210 -218 -210 {lab=#net4}
N -232 50 -218 50 {lab=#net5}
N -82 -210 -68 -210 {lab=#net6}
N -82 50 -68 50 {lab=#net7}
N 68 -210 82 -210 {lab=#net8}
N 68 50 82 50 {lab=#net9}
N 218 -210 232 -210 {lab=#net10}
N 218 50 232 50 {lab=#net11}
N 368 -210 382 -210 {lab=#net12}
N 368 50 382 50 {lab=#net13}
N 518 -210 545 -210 {lab=#net14}
N 545 -210 572 -210 {lab=#net14}
N 545 -210 545 -100 {lab=#net14}
N -515 -100 545 -100 {lab=#net14}
N -515 -100 -515 30 {lab=#net14}
N -535 30 -515 30 {lab=#net14}
N 518 50 545 50 {lab=#net15}
N 545 50 572 50 {lab=#net15}
N 545 -60 545 50 {lab=#net15}
N -495 -60 545 -60 {lab=#net15}
N -495 -190 -495 -60 {lab=#net15}
N -535 -190 -495 -190 {lab=#net15}
N 708 -210 735 -210 {lab=PHI1}
N 735 -210 762 -210 {lab=PHI1}
N 735 -295 735 -210 {lab=PHI1}
N 735 -295 940 -295 {lab=PHI1}
N 898 -210 940 -210 {lab=PHI1_B}
N 708 50 735 50 {lab=PHI2}
N 735 50 762 50 {lab=PHI2}
N 735 50 735 135 {lab=PHI2}
N 735 135 940 135 {lab=PHI2}
N 898 50 940 50 {lab=PHI2_B}
N 0 490 82 490 {lab=VIN}
N 258 490 360 490 {lab=A}
N 360 490 462 490 {lab=A}
N 360 490 360 585 {lab=A}
N 360 645 360 695 {lab=VSS}
N 638 490 660 490 {lab=VX}
N 660 490 700 490 {lab=VX}
N 700 490 870 490 {lab=VX}
N 700 490 700 585 {lab=VX}
N 700 645 700 695 {lab=VSS}
N 660 370 660 490 {lab=VX}
N 660 370 675 370 {lab=VX}
C {devices/iopin.sym} -780 -275 0 1 {name=p_vdd lab=VDD}
C {devices/iopin.sym} -780 -235 0 1 {name=p_vss lab=VSS}
C {devices/ipin.sym} -790 20 0 0 {name=p_clk lab=CLK}
C {inv_cell.sym} -650 20 0 0 {name=XINV0 WN=1.0 WP=2.5 LCH=0.15}
C {devices/lab_pin.sym} -650 -44 0 0 {name=l_vdd0 lab=VDD}
C {devices/lab_pin.sym} -650 84 0 0 {name=l_vss0 lab=VSS}
C {nand2_cell.sym} -460 -210 0 0 {name=XNAND_A}
C {devices/lab_pin.sym} -460 -278 0 0 {name=lv_na lab=VDD}
C {devices/lab_pin.sym} -460 -142 0 0 {name=lg_na lab=VSS}
C {nand2_cell.sym} -460 50 0 0 {name=XNAND_B}
C {devices/lab_pin.sym} -460 -18 0 0 {name=lv_nb lab=VDD}
C {devices/lab_pin.sym} -460 118 0 0 {name=lg_nb lab=VSS}
C {inv_cell.sym} -300 -210 0 0 {name=XDA1 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} -300 -274 0 0 {name=lv_da1 lab=VDD}
C {devices/lab_pin.sym} -300 -146 0 0 {name=lg_da1 lab=VSS}
C {inv_cell.sym} -300 50 0 0 {name=XDB1 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} -300 -14 0 0 {name=lv_db1 lab=VDD}
C {devices/lab_pin.sym} -300 114 0 0 {name=lg_db1 lab=VSS}
C {inv_cell.sym} -150 -210 0 0 {name=XDA2 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} -150 -274 0 0 {name=lv_da2 lab=VDD}
C {devices/lab_pin.sym} -150 -146 0 0 {name=lg_da2 lab=VSS}
C {inv_cell.sym} -150 50 0 0 {name=XDB2 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} -150 -14 0 0 {name=lv_db2 lab=VDD}
C {devices/lab_pin.sym} -150 114 0 0 {name=lg_db2 lab=VSS}
C {inv_cell.sym} 0 -210 0 0 {name=XDA3 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 0 -274 0 0 {name=lv_da3 lab=VDD}
C {devices/lab_pin.sym} 0 -146 0 0 {name=lg_da3 lab=VSS}
C {inv_cell.sym} 0 50 0 0 {name=XDB3 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 0 -14 0 0 {name=lv_db3 lab=VDD}
C {devices/lab_pin.sym} 0 114 0 0 {name=lg_db3 lab=VSS}
C {inv_cell.sym} 150 -210 0 0 {name=XDA4 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 150 -274 0 0 {name=lv_da4 lab=VDD}
C {devices/lab_pin.sym} 150 -146 0 0 {name=lg_da4 lab=VSS}
C {inv_cell.sym} 150 50 0 0 {name=XDB4 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 150 -14 0 0 {name=lv_db4 lab=VDD}
C {devices/lab_pin.sym} 150 114 0 0 {name=lg_db4 lab=VSS}
C {inv_cell.sym} 300 -210 0 0 {name=XDA5 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 300 -274 0 0 {name=lv_da5 lab=VDD}
C {devices/lab_pin.sym} 300 -146 0 0 {name=lg_da5 lab=VSS}
C {inv_cell.sym} 300 50 0 0 {name=XDB5 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 300 -14 0 0 {name=lv_db5 lab=VDD}
C {devices/lab_pin.sym} 300 114 0 0 {name=lg_db5 lab=VSS}
C {inv_cell.sym} 450 -210 0 0 {name=XDA6 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 450 -274 0 0 {name=lv_da6 lab=VDD}
C {devices/lab_pin.sym} 450 -146 0 0 {name=lg_da6 lab=VSS}
C {inv_cell.sym} 450 50 0 0 {name=XDB6 WN=0.6 WP=1.5 LCH=0.95}
C {devices/lab_pin.sym} 450 -14 0 0 {name=lv_db6 lab=VDD}
C {devices/lab_pin.sym} 450 114 0 0 {name=lg_db6 lab=VSS}
C {inv_cell.sym} 640 -210 0 0 {name=XBUF1A WN=2.0 WP=6.0 LCH=0.15}
C {devices/lab_pin.sym} 640 -274 0 0 {name=lv_b1a lab=VDD}
C {devices/lab_pin.sym} 640 -146 0 0 {name=lg_b1a lab=VSS}
C {devices/opin.sym} 940 -295 0 0 {name=p_phi1 lab=PHI1}
C {inv_cell.sym} 830 -210 0 0 {name=XBUF1B WN=2.0 WP=6.0 LCH=0.15}
C {devices/lab_pin.sym} 830 -274 0 0 {name=lv_b1b lab=VDD}
C {devices/lab_pin.sym} 830 -146 0 0 {name=lg_b1b lab=VSS}
C {devices/opin.sym} 940 -210 0 0 {name=p_phi1b lab=PHI1_B}
C {inv_cell.sym} 640 50 0 0 {name=XBUF2A WN=2.0 WP=6.0 LCH=0.15}
C {devices/lab_pin.sym} 640 -14 0 0 {name=lv_b2a lab=VDD}
C {devices/lab_pin.sym} 640 114 0 0 {name=lg_b2a lab=VSS}
C {devices/opin.sym} 940 135 0 0 {name=p_phi2 lab=PHI2}
C {inv_cell.sym} 830 50 0 0 {name=XBUF2B WN=2.0 WP=6.0 LCH=0.15}
C {devices/lab_pin.sym} 830 -14 0 0 {name=lv_b2b lab=VDD}
C {devices/lab_pin.sym} 830 114 0 0 {name=lg_b2b lab=VSS}
C {devices/opin.sym} 940 50 0 0 {name=p_phi2b lab=PHI2_B}
C {devices/ipin.sym} 10 490 0 0 {name=p_vin lab=VIN}
C {tg_switch.sym} 170 490 0 0 {name=XTG1}
C {devices/lab_pin.sym} 138 422 0 0 {name=l_tg1_pb lab=PHI1_B}
C {devices/lab_pin.sym} 202 422 0 1 {name=l_tg1_vdd lab=VDD}
C {devices/lab_pin.sym} 138 558 0 0 {name=l_tg1_p lab=PHI1}
C {devices/lab_pin.sym} 202 558 0 1 {name=l_tg1_vss lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} 360 615 0 0 {name=C1 model=cap_mim_m3_1 W=4.85 L=9.85 MF=1}
C {devices/lab_pin.sym} 360 695 0 0 {name=l_c1_vss lab=VSS}
C {tg_switch.sym} 550 490 0 0 {name=XTG2}
C {devices/lab_pin.sym} 518 422 0 0 {name=l_tg2_pb lab=PHI2_B}
C {devices/lab_pin.sym} 582 422 0 1 {name=l_tg2_vdd lab=VDD}
C {devices/lab_pin.sym} 518 558 0 0 {name=l_tg2_p lab=PHI2}
C {devices/lab_pin.sym} 582 558 0 1 {name=l_tg2_vss lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} 700 615 0 0 {name=C2 model=cap_mim_m3_1 W=4.85 L=9.85 MF=8}
C {devices/lab_pin.sym} 700 695 0 0 {name=l_c2_vss lab=VSS}
C {tg_dummy.sym} 760 370 0 0 {name=XDUM2}
C {devices/lab_pin.sym} 730 306 0 0 {name=l_d2_gp lab=PHI2}
C {devices/lab_pin.sym} 790 306 0 1 {name=l_d2_vdd lab=VDD}
C {devices/lab_pin.sym} 730 434 0 0 {name=l_d2_gn lab=PHI2_B}
C {devices/lab_pin.sym} 790 434 0 1 {name=l_d2_vss lab=VSS}
C {devices/opin.sym} 870 490 0 0 {name=p_vx lab=VX}
C {lab_pin.sym} 320 490 1 0 {name=p1 sig_type=std_logic lab=A}
C {sky130_fd_pr/corner.sym} -790 280 0 0 {name=CORNER only_toplevel=false corner=tt}
C {code.sym} -640 290 0 0 {name=simulate only_toplevel=true value="
* --- 1. Nguon nuoi & Noi dat ---
V_vss VSS 0 0
V_vdd VDD VSS 1.8

* --- 2. Xung nhip dau vao CLK = 10 MHz (Chu ky T = 100ns) ---
V_clk CLK VSS PULSE(0 1.8 5n 0.4n 0.4n 49.6n 100n)

* --- 3. Tao song thuc te cho VIN (Mac noi tiep 4 nguon ap de cong don) ---
* Thanh phan 1: Tin hieu sach 50kHz (Nam trong dai thong fc ~ 187kHz)
V_sig    N1  VSS SIN(0.9 0.35 50k)

* Thanh phan 2: Nhieu cao tan 1.5MHz, bien do 80mV (Gia lap nhieu nguon xung)
V_noise1 N2  N1  SIN(0   0.08 1.5M)

* Thanh phan 3: Nhieu cao tan 4MHz, bien do 60mV (Gia lap song hai RF)
V_noise2 N3  N2  SIN(0   0.06 4M)

* Thanh phan 4: Nhieu trang ngau nhien (25mV RMS, cap nhat moi 1ns)
V_white  VIN N3  TRNOISE(25m 1n 0 0)

* --- 4. Thiet lap bo giai & Chay mo phong mien thoi gian dai ---
.option reltol=1e-3 abstol=1e-10 vntol=1e-5 method=gear rshunt=1e12 cshunt=1e-16 gmin=1e-11
.ic v(vx)=0.9

.control
    set ngbehavior=hsa
    set ng_nomodcheck

    ; Chay 200us (10 chu ky cua song 50kHz), buoc toi da 2.5ns
    tran 5n 200u 0 2.5n

    ; Xoa vector rong va luu du lieu song ra file .raw
    remzerovec
    write sc_lpf_noisy.raw

    ; Ve chong song dau vao nhieu v(vin) va song dau ra da loc sach v(vx)
    plot v(vin) v(vx)
.endc
"}
