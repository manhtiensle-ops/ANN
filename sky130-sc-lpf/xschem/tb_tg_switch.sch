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
T {TB2: CMOS Transmission Gate On-Resistance Sweep (tg_switch)} -530 -308 0 0 0.34 0.34 {font=Sans style=bold}
T {DC Sweep Vin = 0 -> 1.8 V, dVds = 1 mV | Target: Ron < 5.0 kOhm across rail} -530 -274 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -470 -180 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -470 -210 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -470 -150 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -370 -180 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -370 -210 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -370 -150 0 0 {name=g_sup_vss lab=0}
C {devices/vsource.sym} -470 -40 0 0 {name=Vphi value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -470 -70 0 0 {name=l_vphi lab=PHI}
C {devices/gnd.sym} -470 -10 0 0 {name=g_vphi lab=0}
C {devices/vsource.sym} -370 -40 0 0 {name=Vphb value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -370 -70 0 0 {name=l_vphb lab=PHI_B}
C {devices/gnd.sym} -370 -10 0 0 {name=g_vphb lab=0}
C {devices/vsource.sym} -470 110 0 0 {name=Vin value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -470 80 0 0 {name=l_vin lab=VIN}
C {devices/gnd.sym} -470 140 0 0 {name=g_vin lab=0}
C {devices/lab_pin.sym} -195 -135 0 0 {name=l_tg_in lab=VIN}
C {tg_switch.sym} -50 -135 0 0 {name=XTG}
C {devices/lab_pin.sym} -82 -203 0 0 {name=l_tg_pb lab=PHI_B}
C {devices/lab_pin.sym} -18 -203 0 1 {name=l_tg_vdd lab=VDD}
C {devices/lab_pin.sym} -82 -67 0 0 {name=l_tg_p lab=PHI}
C {devices/lab_pin.sym} -18 -67 0 1 {name=l_tg_vss lab=VSS}
C {devices/lab_pin.sym} 115 -135 0 0 {name=l_vout_tg lab=VOUT}
C {devices/vsource.sym} 165 -105 0 0 {name=Vtst value=1m savecurrent=false}
C {devices/lab_pin.sym} 165 -75 0 1 {name=l_vtst_m lab=VIN}
C {sky130_fd_pr/nfet_01v8.sym} -30 55 0 0 {name=MN_ONLY model=nfet_01v8 W=2.0 L=0.15 nf=1 mult=1}
C {devices/lab_pin.sym} -120 55 0 0 {name=l_mn_g lab=PHI}
C {devices/lab_pin.sym} -120 85 0 0 {name=l_mn_s lab=VIN}
C {devices/lab_pin.sym} 35 55 0 1 {name=l_mn_b lab=VSS}
C {devices/lab_pin.sym} 115 25 0 0 {name=l_vout_n lab=VOUT_N}
C {devices/vsource.sym} 165 55 0 0 {name=Vtn value=1m savecurrent=false}
C {devices/lab_pin.sym} 165 85 0 1 {name=l_vtn_m lab=VIN}
C {sky130_fd_pr/pfet_01v8.sym} -30 210 0 0 {name=MP_ONLY model=pfet_01v8 W=6.0 L=0.15 nf=2 mult=1}
C {devices/lab_pin.sym} -120 180 0 0 {name=l_mp_s lab=VIN}
C {devices/lab_pin.sym} -120 210 0 0 {name=l_mp_g lab=PHI_B}
C {devices/lab_pin.sym} 35 210 0 1 {name=l_mp_b lab=VDD}
C {devices/lab_pin.sym} 115 240 0 0 {name=l_vout_p lab=VOUT_P}
C {devices/vsource.sym} 165 270 0 0 {name=Vtp value=1m savecurrent=false}
C {devices/lab_pin.sym} 165 300 0 1 {name=l_vtp_m lab=VIN}
C {sky130_fd_pr/corner.sym} 350 -230 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 350 -90 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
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
.endc"}
N -195 -135 -138 -135 {}
N 38 -135 115 -135 {lab=VOUT}
N 115 -135 165 -135 {}
N -120 55 -50 55 {}
N -120 85 -10 85 {}
N -10 55 35 55 {}
N -10 25 115 25 {lab=VOUT_N}
N 115 25 165 25 {}
N -120 180 -10 180 {}
N -120 210 -50 210 {}
N -10 210 35 210 {}
N -10 240 115 240 {lab=VOUT_P}
N 115 240 165 240 {}
