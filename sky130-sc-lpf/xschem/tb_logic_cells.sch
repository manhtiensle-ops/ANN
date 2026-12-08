v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -560 -340 1210 -340 {dash=3}
L 4 1210 -340 1210 360 {dash=3}
L 4 1210 360 -560 360 {dash=3}
L 4 -560 360 -560 -340 {dash=3}
T {TB0: Digital Leaf Cells Verification (inv_cell, nand2_cell, and2_cell)} -530 -308 0 0 0.34 0.34 {font=Sans style=bold}
T {VDD = 1.8 V, VSS = 0 V | DC Inverter VTC + 4-State Truth Table (.tran, CL = 10 fF)} -530 -274 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -470 -175 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -470 -205 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -470 -145 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -360 -175 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -360 -205 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -360 -145 0 0 {name=g_sup_vss lab=0}
C {devices/vsource.sym} -470 -20 0 0 {name=Va value="pulse(0 1.8 5n 0.2n 0.2n 49.8n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -470 -50 0 0 {name=l_va lab=IN_A}
C {devices/gnd.sym} -470 10 0 0 {name=g_va lab=0}
C {devices/vsource.sym} -470 130 0 0 {name=Vb value="pulse(0 1.8 5n 0.2n 0.2n 99.8n 200n)" savecurrent=false}
C {devices/lab_pin.sym} -470 100 0 0 {name=l_vb lab=IN_B}
C {devices/gnd.sym} -470 160 0 0 {name=g_vb lab=0}
C {devices/lab_pin.sym} -175 -135 0 0 {name=l_not_a lab=IN_A}
C {inv_cell.sym} -40 -135 0 0 {name=XNOT WN=1.0 WP=2.5 LCH=0.15}
C {devices/lab_pin.sym} -40 -199 0 0 {name=lv_not lab=VDD}
C {devices/lab_pin.sym} -40 -71 0 0 {name=lg_not lab=VSS}
C {devices/lab_pin.sym} 195 -135 0 1 {name=l_out_not lab=OUT_NOT}
C {devices/capa.sym} 125 -85 0 0 {name=CL_NOT value=10f m=1}
C {devices/gnd.sym} 125 -55 0 0 {name=g_cnot lab=0}
C {devices/lab_pin.sym} -175 15 0 0 {name=l_nand_a lab=IN_A}
C {devices/lab_pin.sym} -175 55 0 0 {name=l_nand_b lab=IN_B}
C {nand2_cell.sym} -40 35 0 0 {name=XNAND}
C {devices/lab_pin.sym} -40 -33 0 0 {name=lv_nand lab=VDD}
C {devices/lab_pin.sym} -40 103 0 0 {name=lg_nand lab=VSS}
C {devices/lab_pin.sym} 195 35 0 1 {name=l_out_nand lab=OUT_NAND}
C {devices/capa.sym} 125 85 0 0 {name=CL_NAND value=10f m=1}
C {devices/gnd.sym} 125 115 0 0 {name=g_cnand lab=0}
C {devices/lab_pin.sym} -175 205 0 0 {name=l_and_a lab=IN_A}
C {devices/lab_pin.sym} -175 245 0 0 {name=l_and_b lab=IN_B}
C {and2_cell.sym} -40 225 0 0 {name=XAND}
C {devices/lab_pin.sym} -40 157 0 0 {name=lv_and lab=VDD}
C {devices/lab_pin.sym} -40 293 0 0 {name=lg_and lab=VSS}
C {devices/lab_pin.sym} 195 225 0 1 {name=l_out_and lab=OUT_AND}
C {devices/capa.sym} 125 275 0 0 {name=CL_AND value=10f m=1}
C {devices/gnd.sym} 125 305 0 0 {name=g_cand lab=0}
C {sky130_fd_pr/corner.sym} 380 -230 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 380 -90 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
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
.endc"}
N -175 -135 -108 -135 {}
N 28 -135 125 -135 {lab=OUT_NOT}
N 125 -135 195 -135 {}
N 125 -135 125 -115 {}
N -175 15 -115 15 {}
N -175 55 -115 55 {}
N 35 35 125 35 {lab=OUT_NAND}
N 125 35 195 35 {}
N 125 35 125 55 {}
N -175 205 -115 205 {}
N -175 245 -115 245 {}
N 35 225 125 225 {lab=OUT_AND}
N 125 225 195 225 {}
N 125 225 125 245 {}
