v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -560 -320 1180 -320 {dash=3}
L 4 1180 -320 1180 310 {dash=3}
L 4 1180 310 -560 310 {dash=3}
L 4 -560 310 -560 -320 {dash=3}
T {TB3: Switched-Capacitor Core Charge-Sharing Verification (sc_core)} -530 -288 0 0 0.34 0.34 {font=Sans style=bold}
T {Ideal 10 MHz non-overlapping clocks (t_nov = 3 ns) + 0.5 -> 1.3 V step -> C1:C2 = 1:8} -530 -254 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -470 -160 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -470 -190 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -470 -130 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -360 -160 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -360 -190 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -360 -130 0 0 {name=g_sup_vss lab=0}
C {devices/vsource.sym} -470 -35 0 0 {name=Vin value="pulse(0.5 1.3 200n 0.5n 0.5n 6u 12u)" savecurrent=false}
C {devices/lab_pin.sym} -470 -65 0 0 {name=l_sc_vin lab=VIN}
C {devices/gnd.sym} -470 -5 0 0 {name=g_sc_vin lab=0}
C {devices/vsource.sym} -470 95 0 0 {name=Vphi1 value="pulse(0 1.8 3n 0.2n 0.2n 46.8n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -470 65 0 0 {name=l_phi1 lab=PHI1}
C {devices/gnd.sym} -470 125 0 0 {name=g_phi1 lab=0}
C {devices/vsource.sym} -470 220 0 0 {name=Vphi1b value="pulse(1.8 0 3n 0.2n 0.2n 46.8n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -470 190 0 0 {name=l_phi1_b lab=PHI1_B}
C {devices/gnd.sym} -470 250 0 0 {name=g_phi1_b lab=0}
C {devices/vsource.sym} -170 95 0 0 {name=Vphi2 value="pulse(0 1.8 53n 0.2n 0.2n 46.8n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -170 65 0 0 {name=l_phi2 lab=PHI2}
C {devices/gnd.sym} -170 125 0 0 {name=g_phi2 lab=0}
C {devices/vsource.sym} -170 220 0 0 {name=Vphi2b value="pulse(1.8 0 53n 0.2n 0.2n 46.8n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -170 190 0 0 {name=l_phi2_b lab=PHI2_B}
C {devices/gnd.sym} -170 250 0 0 {name=g_phi2_b lab=0}
C {sc_core.sym} 150 -75 0 0 {name=XSC}
C {devices/lab_pin.sym} -30 -110 0 0 {name=l_xsc_0 lab=VIN}
C {devices/lab_pin.sym} -30 -80 0 0 {name=l_xsc_1 lab=PHI1}
C {devices/lab_pin.sym} -30 -57 0 0 {name=l_xsc_2 lab=PHI1_B}
C {devices/lab_pin.sym} -30 -34 0 0 {name=l_xsc_3 lab=PHI2}
C {devices/lab_pin.sym} -30 -11 0 0 {name=l_xsc_4 lab=PHI2_B}
C {devices/lab_pin.sym} 150 -190 0 0 {name=lv_sc lab=VDD}
C {devices/lab_pin.sym} 150 40 0 0 {name=lg_sc lab=VSS}
C {devices/lab_pin.sym} 345 -110 0 1 {name=lo_vx lab=VX}
C {sky130_fd_pr/corner.sym} 430 -210 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 430 -65 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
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
.endc"}
N -30 -110 25 -110 {}
N -30 -80 25 -80 {}
N -30 -57 25 -57 {}
N -30 -34 25 -34 {}
N -30 -11 25 -11 {}
N 275 -110 345 -110 {lab=VX}
