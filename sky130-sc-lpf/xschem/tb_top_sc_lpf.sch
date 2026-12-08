v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -560 -305 1180 -305 {dash=3}
L 4 1180 -305 1180 305 {dash=3}
L 4 1180 305 -560 305 {dash=3}
L 4 -560 305 -560 -305 {dash=3}
T {TB5: Top-Level SC-LPF Coherent Single-Tone FFT Testbench (top_sc_lpf)} -530 -273 0 0 0.34 0.34 {font=Sans style=bold}
T {f0 = 58.59375 kHz (M=3, N=512), f_clk = 10 MHz, CL = 1 pF | 64 settling + 512 FFT clocks} -530 -239 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -470 -145 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -470 -175 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -470 -115 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -360 -145 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -360 -175 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -360 -115 0 0 {name=g_sup_vss lab=0}
C {devices/vsource.sym} -450 -25 0 0 {name=Vin value="sin(0.9 0.20 58593.75 0 0 0)" savecurrent=false}
C {devices/lab_pin.sym} -185 -55 0 1 {name=l_vin_coh lab=VIN_COH}
C {devices/gnd.sym} -450 5 0 0 {name=g_vin_coh lab=0}
C {devices/vsource.sym} -450 85 0 0 {name=Vclk value="pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -205 5 0 0 {name=l_clk_coh lab=CLK}
C {devices/gnd.sym} -450 115 0 0 {name=g_clk_coh lab=0}
C {devices/isource.sym} -240 175 0 0 {name=Ib value=30u}
C {devices/lab_pin.sym} -240 145 0 0 {name=l_ib_vdd lab=VDD}
C {devices/lab_pin.sym} -165 35 0 0 {name=l_ib_coh lab=IB}
C {top_sc_lpf.sym} 0 0 0 0 {name=XDUT}
C {devices/lab_pin.sym} 0 -93 0 0 {name=lv_top lab=VDD}
C {devices/lab_pin.sym} 0 93 0 0 {name=lg_top lab=VSS}
C {devices/lab_pin.sym} 250 0 0 1 {name=lo_top lab=VOUT}
C {devices/capa.sym} 200 45 0 0 {name=CL value=1p m=1}
C {devices/gnd.sym} 200 75 0 0 {name=g_cl_top lab=0}
C {sky130_fd_pr/corner.sym} 350 -195 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 350 -55 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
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
.endc"}
N -450 -55 -185 -55 {}
N -185 -55 -185 -25 {}
N -185 -25 -115 -25 {lab=VIN_COH}
N -450 55 -205 55 {}
N -205 5 -205 55 {}
N -205 5 -115 5 {lab=CLK}
N -240 205 -165 205 {}
N -165 35 -165 205 {}
N -165 35 -115 35 {lab=IB}
N 115 0 200 0 {lab=VOUT}
N 200 0 250 0 {}
N 200 0 200 15 {}
