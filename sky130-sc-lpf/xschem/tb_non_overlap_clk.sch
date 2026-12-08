v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -520 -270 1180 -270 {dash=3}
L 4 1180 -270 1180 330 {dash=3}
L 4 1180 330 -520 330 {dash=3}
L 4 -520 330 -520 -270 {dash=3}
T {TB1: 10 MHz Non-Overlapping Clock Generator (non_overlap_clk)} -490 -238 0 0 0.34 0.34 {font=Sans style=bold}
T {CL = 25 fF per phase -> Target: t_nov in [2, 5] ns, overlap < 0.05 V^2 (.tran 10p 250n)} -490 -204 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -440 -105 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -440 -135 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -440 -75 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -330 -105 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -330 -135 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -330 -75 0 0 {name=g_sup_vss lab=0}
C {devices/vsource.sym} -430 30 0 0 {name=Vclk value="pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)" savecurrent=false}
C {devices/gnd.sym} -430 60 0 0 {name=g_clk lab=0}
C {devices/lab_pin.sym} -260 0 0 0 {name=l_clk_in lab=CLK}
C {non_overlap_clk.sym} -50 0 0 0 {name=XCLK}
C {devices/lab_pin.sym} -50 -105 0 0 {name=lv_clk lab=VDD}
C {devices/lab_pin.sym} -50 105 0 0 {name=lg_clk lab=VSS}
C {devices/lab_pin.sym} 220 -145 0 1 {name=lo_p1 lab=PHI1}
C {devices/capa.sym} 180 -115 0 0 {name=CL1 value=25f m=1}
C {devices/gnd.sym} 180 -85 0 0 {name=gc1 lab=0}
C {devices/lab_pin.sym} 355 -145 0 1 {name=lo_p1b lab=PHI1_B}
C {devices/capa.sym} 315 -115 0 0 {name=CL1B value=25f m=1}
C {devices/gnd.sym} 315 -85 0 0 {name=gc1b lab=0}
C {devices/lab_pin.sym} 355 85 0 1 {name=lo_p2 lab=PHI2}
C {devices/capa.sym} 315 125 0 0 {name=CL2 value=25f m=1}
C {devices/gnd.sym} 315 155 0 0 {name=gc2 lab=0}
C {devices/lab_pin.sym} 220 85 0 1 {name=lo_p2b lab=PHI2_B}
C {devices/capa.sym} 180 125 0 0 {name=CL2B value=25f m=1}
C {devices/gnd.sym} 180 155 0 0 {name=gc2b lab=0}
C {sky130_fd_pr/corner.sym} 470 -185 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 470 -50 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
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
.endc"}
N -430 0 -260 0 {lab=CLK}
N -260 0 -185 0 {}
N 85 -45 140 -45 {}
N 140 -145 140 -45 {}
N 140 -145 180 -145 {lab=PHI1}
N 180 -145 220 -145 {}
N 85 -15 275 -15 {}
N 275 -145 275 -15 {}
N 275 -145 315 -145 {lab=PHI1_B}
N 315 -145 355 -145 {}
N 85 15 275 15 {}
N 275 15 275 85 {}
N 275 85 315 85 {lab=PHI2}
N 315 85 355 85 {}
N 315 85 315 95 {}
N 85 45 140 45 {}
N 140 45 140 85 {}
N 140 85 180 85 {lab=PHI2_B}
N 180 85 220 85 {}
N 180 85 180 95 {}
