v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -580 -350 1260 -350 {dash=3}
L 4 1260 -350 1260 440 {dash=3}
L 4 1260 440 -580 440 {dash=3}
L 4 -580 440 -580 -350 {dash=3}
T {TB4: 5T-OTA .op, Open-Loop .ac (Lfb=1GH, Cfb=1GF) & Unity-Gain .tran} -550 -318 0 0 0.34 0.34 {font=Sans style=bold}
T {Targets: M1-M5 Sat | AOL > 40 dB | GBW > 10 MHz | PM >= 60 deg | CL = 1 pF} -550 -284 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -500 -180 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -500 -210 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -500 -150 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -400 -180 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -400 -210 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -400 -150 0 0 {name=g_sup_vss lab=0}
C {devices/vsource.sym} -300 -180 0 0 {name=Vcm value=0.9 savecurrent=false}
C {devices/lab_pin.sym} -300 -210 0 0 {name=l_vcm lab=VCM}
C {devices/gnd.sym} -300 -150 0 0 {name=g_vcm lab=0}
C {devices/isource.sym} -190 -100 0 0 {name=Ib1 value=30u}
C {devices/lab_pin.sym} -190 -130 0 0 {name=l_ib1_vdd lab=VDD}
C {devices/lab_pin.sym} -190 -65 0 0 {name=l_ib1_net lab=IB1}
C {devices/vsource.sym} -290 -45 0 0 {name=Vac value="dc 0 ac 1" savecurrent=false}
C {devices/lab_pin.sym} -135 -140 0 0 {name=l_inp1_net lab=INP1}
C {devices/lab_pin.sym} -290 -15 0 0 {name=l_vac_vcm lab=VCM}
C {ota_5t.sym} 40 -110 0 0 {name=XOTA_AC}
C {devices/lab_pin.sym} 40 -210 0 0 {name=lv_ac lab=VDD}
C {devices/lab_pin.sym} 40 -10 0 0 {name=lg_ac lab=VSS}
C {devices/lab_pin.sym} 260 -120 0 1 {name=lo_vac lab=VOUT_AC}
C {devices/capa.sym} 260 -75 0 0 {name=CL1 value=1p m=1}
C {devices/gnd.sym} 260 -45 0 0 {name=g_cl1 lab=0}
C {devices/ind.sym} 40 40 1 0 {name=Lfb value=1G m=1}
C {devices/lab_pin.sym} -115 25 0 1 {name=l_inn1_net lab=INN1}
C {devices/capa.sym} -115 75 0 0 {name=Cfb value=1G m=1}
C {devices/gnd.sym} -115 105 0 0 {name=g_cfb lab=0}
C {devices/vsource.sym} -290 175 0 0 {name=Vstep value="pulse(0.70 1.10 40n 0.5n 0.5n 160n 360n)" savecurrent=false}
C {devices/lab_pin.sym} -150 145 0 0 {name=l_inp2_net lab=INP2}
C {devices/gnd.sym} -290 205 0 0 {name=g_vstep lab=0}
C {devices/isource.sym} -190 250 0 0 {name=Ib2 value=30u}
C {devices/lab_pin.sym} -190 220 0 0 {name=l_ib2_vdd lab=VDD}
C {devices/lab_pin.sym} -190 280 0 0 {name=l_ib2_net lab=IB2}
C {ota_5t.sym} 40 205 0 0 {name=XOTA_TR}
C {devices/lab_pin.sym} 40 105 0 0 {name=lv_tr lab=VDD}
C {devices/lab_pin.sym} 40 305 0 0 {name=lg_tr lab=VSS}
C {devices/lab_pin.sym} 260 195 0 1 {name=lo_vtr lab=VOUT_TR}
C {devices/capa.sym} 260 240 0 0 {name=CL2 value=1p m=1}
C {devices/gnd.sym} 260 270 0 0 {name=g_cl2 lab=0}
C {sky130_fd_pr/corner.sym} 385 -255 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 385 -135 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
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
.endc"}
N -190 -70 -190 -65 {}
N -190 -65 -75 -65 {lab=IB1}
N -290 -140 -290 -75 {}
N -290 -140 -135 -140 {lab=INP1}
N -135 -140 -75 -140 {}
N 155 -120 205 -120 {lab=VOUT_AC}
N 205 -120 260 -120 {}
N 260 -120 260 -105 {}
N 205 -120 205 40 {}
N 70 40 205 40 {}
N -115 40 10 40 {}
N -115 -100 -115 25 {}
N -115 25 -115 40 {}
N -115 -100 -75 -100 {lab=INN1}
N -115 40 -115 45 {}
N -290 145 -150 145 {}
N -150 145 -150 175 {}
N -150 175 -75 175 {lab=INP2}
N -190 250 -190 280 {}
N -190 280 -135 280 {}
N -135 250 -135 280 {}
N -135 250 -75 250 {lab=IB2}
N 155 195 205 195 {lab=VOUT_TR}
N 205 195 260 195 {}
N 260 195 260 210 {}
N 205 195 205 325 {}
N -105 325 205 325 {}
N -105 215 -105 325 {}
N -105 215 -75 215 {}
