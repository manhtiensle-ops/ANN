v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -20 -220 40 -220 {lab=V_in}
N -20 -200 40 -200 {lab=CLK}
N -20 -180 40 -180 {lab=CLKB}
N 160 -220 240 -220 {lab=V_out}
N 100 -300 100 -260 {lab=V_dd}
N 100 -140 100 -100 {lab=0}
N 200 -220 200 -180 {lab=V_out}
N 200 -120 200 -100 {lab=0}
N -180 -350 -180 -320 {lab=V_dd}
N -180 -290 -180 -260 {lab=0}
N -280 -350 -280 -320 {lab=V_in}
N -280 -290 -280 -260 {lab=0}
N -260 -220 -260 -190 {lab=CLK}
N -260 -160 -260 -130 {lab=0}
N -150 -120 -150 -90 {lab=CLKB}
N -150 -60 -150 -30 {lab=0}
C {tg_switch.sym} 100 -200 0 0 {name=x1}
C {devices/lab_pin.sym} -20 -220 0 0 {name=p1 sig_type=std_logic lab=V_in}
C {devices/lab_pin.sym} -20 -200 0 0 {name=p2 sig_type=std_logic lab=CLK}
C {devices/lab_pin.sym} -20 -180 0 0 {name=p3 sig_type=std_logic lab=CLKB}
C {devices/lab_pin.sym} 240 -220 2 0 {name=p4 sig_type=std_logic lab=V_out}
C {devices/lab_pin.sym} 100 -300 1 0 {name=p5 sig_type=std_logic lab=V_dd}
C {devices/gnd.sym} 100 -100 0 0 {name=l7 lab=0}
C {devices/capa.sym} 200 -150 0 0 {name=C1
m=1
value=1.6p
footprint=1206
device="ceramic capacitor"}
C {devices/gnd.sym} 200 -120 0 0 {name=l6 lab=0}
C {devices/vsource.sym} -180 -320 0 1 {name=V1 value=1.8 savecurrent=false}
C {devices/gnd.sym} -180 -290 0 0 {name=l1 lab=0}
C {devices/lab_pin.sym} -180 -350 2 1 {name=p6 sig_type=std_logic lab=V_dd}
C {devices/vsource.sym} -280 -320 0 1 {name=V2 value="SIN(0.9 0.9 500k)" savecurrent=false}
C {devices/gnd.sym} -280 -290 0 0 {name=l3 lab=0}
C {devices/lab_pin.sym} -280 -350 2 1 {name=p7 sig_type=std_logic lab=V_in}
C {devices/vsource.sym} -260 -190 0 1 {name=V4 value="PULSE(0 1.8 0 100p 100p 99.9n 200n)" savecurrent=false}
C {devices/gnd.sym} -260 -160 0 0 {name=l5 lab=0}
C {devices/lab_pin.sym} -260 -220 2 1 {name=p8 sig_type=std_logic lab=CLK}
C {devices/vsource.sym} -150 -90 0 1 {name=V3 value="PULSE(1.8 0 0 100p 100p 99.9n 200n)" savecurrent=false}
C {devices/gnd.sym} -150 -60 0 0 {name=l4 lab=0}
C {devices/lab_pin.sym} -150 -120 2 1 {name=p9 sig_type=std_logic lab=CLKB}
C {devices/code_shown.sym} 430 -490 0 0 {name=s1 only_toplevel=false value="
.tran 1n 2u
.save v(v_in) v(v_out) v(clk) v(clkb)
.control
  run
  plot v(v_in) v(v_out) v(clk)+2
.endc
"}
C {sky130_fd_pr/corner.sym} -170 -510 0 0 {name=CORNER only_toplevel=false corner=tt}
