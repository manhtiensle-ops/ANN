v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -560 -335 1280 -335 {dash=3}
L 4 1280 -335 1280 355 {dash=3}
L 4 1280 355 -560 355 {dash=3}
L 4 -560 355 -560 -335 {dash=3}
T {TB6: Top-Level SC-LPF 11-Tone Schroeder Multisine Bode Testbench} -530 -303 0 0 0.34 0.34 {font=Sans style=bold}
T {N = 256 clocks (df = 39.0625 kHz), 64 settling clocks | Extracts discrete |H(f)| & fc} -530 -269 0 0 0.23 0.23 {layer=4}
C {devices/vsource.sym} -470 -165 0 0 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -470 -195 0 0 {name=l_sup_vdd lab=VDD}
C {devices/gnd.sym} -470 -135 0 0 {name=g_sup_vdd lab=0}
C {devices/vsource.sym} -360 -165 0 0 {name=Vss value=0.0 savecurrent=false}
C {devices/lab_pin.sym} -360 -195 0 0 {name=l_sup_vss lab=VSS}
C {devices/gnd.sym} -360 -135 0 0 {name=g_sup_vss lab=0}
C {devices/lab_pin.sym} -195 -25 0 0 {name=l_vin_ms lab=VIN_MS}
C {devices/vsource.sym} -450 35 0 0 {name=Vclk value="pulse(0 1.8 5n 0.4n 0.4n 49.6n 100n)" savecurrent=false}
C {devices/lab_pin.sym} -195 5 0 0 {name=l_clk_ms lab=CLK}
C {devices/gnd.sym} -450 65 0 0 {name=g_clk_ms lab=0}
C {devices/isource.sym} -240 145 0 0 {name=Ib value=30u}
C {devices/lab_pin.sym} -240 115 0 0 {name=l_ib_ms_vdd lab=VDD}
C {devices/lab_pin.sym} -165 35 0 0 {name=l_ib_ms lab=IB}
C {top_sc_lpf.sym} 0 0 0 0 {name=XDUT}
C {devices/lab_pin.sym} 0 -93 0 0 {name=lv_ms lab=VDD}
C {devices/lab_pin.sym} 0 93 0 0 {name=lg_ms lab=VSS}
C {devices/lab_pin.sym} 250 0 0 1 {name=lo_ms lab=VOUT_MS}
C {devices/capa.sym} 200 45 0 0 {name=CL value=1p m=1}
C {devices/gnd.sym} 200 75 0 0 {name=g_cl_ms lab=0}
C {devices/bsource.sym} 360 -150 0 0 {name=Bvin VAR=V FUNC="0.9
+ + 0.008*sin(6.283185307179586*39062.5*time+0.26)
+ + 0.008*sin(6.283185307179586*78125.0*time+1.43)
+ + 0.008*sin(6.283185307179586*117187.5*time+2.86)
+ + 0.008*sin(6.283185307179586*156250.0*time+0.77)
+ + 0.008*sin(6.283185307179586*195312.5*time+2.20)
+ + 0.008*sin(6.283185307179586*234375.0*time+4.05)
+ + 0.008*sin(6.283185307179586*312500.0*time+1.13)
+ + 0.008*sin(6.283185307179586*468750.0*time+3.51)
+ + 0.008*sin(6.283185307179586*781250.0*time+0.44)
+ + 0.008*sin(6.283185307179586*1562500.0*time+2.63)
+ + 0.008*sin(6.283185307179586*3125000.0*time+5.12)" m=1}
C {devices/lab_pin.sym} 360 -180 0 0 {name=l_bvin_ms lab=VIN_MS}
C {devices/gnd.sym} 360 -120 0 0 {name=g_bvin_ms lab=0}
C {sky130_fd_pr/corner.sym} 360 -245 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code_shown.sym} 360 30 0 0 {name=STIMULI only_toplevel=false place=end value=".temp 27
.options reltol=1e-3 vntol=1e-5 abstol=1e-11 method=gear
.ic v(VOUT_MS)=0.9
.control
set ngbehavior=hsa
set ng_nomodcheck
set num_threads=2
tran 1n 32.0u 0 2n
write tb_top_bode_xschem.raw v(VIN_MS) v(VOUT_MS)
wrdata tb_top_bode_xschem.txt v(VIN_MS) v(VOUT_MS)
.endc"}
N -195 -25 -115 -25 {lab=VIN_MS}
N -450 5 -195 5 {lab=CLK}
N -195 5 -115 5 {}
N -240 175 -165 175 {}
N -165 35 -165 175 {}
N -165 35 -115 35 {lab=IB}
N 115 0 200 0 {lab=VOUT_MS}
N 200 0 250 0 {}
N 200 0 200 15 {}
