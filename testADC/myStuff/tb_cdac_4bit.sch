v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -100 -220 -60 -220 {lab=V_in}
N -100 -200 -60 -200 {lab=CLK}
N -100 -180 -60 -180 {lab=CLKB}
N 60 -220 100 -220 {lab=V_dac}
N 0 -300 0 -260 {lab=V_dd}
N 0 -140 0 -100 {lab=0}
N 240 -230 280 -230 {lab=B3}
N 240 -210 280 -210 {lab=B2}
N 240 -190 280 -190 {lab=B1}
N 240 -170 280 -170 {lab=B0}
N 340 -130 340 -100 {lab=0}
N 400 -200 440 -200 {lab=V_dac}
N -200 40 -200 70 {lab=V_in}
N -200 130 -200 160 {lab=0}
N -100 40 -100 70 {lab=V_dd}
N -100 130 -100 160 {lab=0}
N 0 40 0 70 {lab=CLK}
N 0 130 0 160 {lab=0}
N 100 40 100 70 {lab=CLKB}
N 100 130 100 160 {lab=0}
N -200 190 -200 220 {lab=B3}
N -200 280 -200 310 {lab=0}
N -100 190 -100 220 {lab=B2}
N -100 280 -100 310 {lab=0}
N 0 190 0 220 {lab=B1}
N 0 280 0 310 {lab=0}
N 100 190 100 220 {lab=B0}
N 100 280 100 310 {lab=0}
C {tg_switch.sym} 0 -200 0 0 {name=x1}
C {cdac_4bit.sym} 340 -200 0 0 {name=x2}
C {devices/lab_pin.sym} -100 -220 0 0 {name=p1 sig_type=std_logic lab=V_in}
C {devices/lab_pin.sym} -100 -200 0 0 {name=p2 sig_type=std_logic lab=CLK}
C {devices/lab_pin.sym} -100 -180 0 0 {name=p3 sig_type=std_logic lab=CLKB}
C {devices/lab_pin.sym} 100 -220 2 0 {name=p4 sig_type=std_logic lab=V_dac}
C {devices/lab_pin.sym} 0 -300 1 0 {name=p5 sig_type=std_logic lab=V_dd}
C {devices/gnd.sym} 0 -100 0 0 {name=l1 lab=0}
C {devices/lab_pin.sym} 240 -230 0 0 {name=p6 sig_type=std_logic lab=B3}
C {devices/lab_pin.sym} 240 -210 0 0 {name=p7 sig_type=std_logic lab=B2}
C {devices/lab_pin.sym} 240 -190 0 0 {name=p8 sig_type=std_logic lab=B1}
C {devices/lab_pin.sym} 240 -170 0 0 {name=p9 sig_type=std_logic lab=B0}
C {devices/gnd.sym} 340 -100 0 0 {name=l2 lab=0}
C {devices/lab_pin.sym} 440 -200 2 0 {name=p10 sig_type=std_logic lab=V_dac}
C {devices/vsource.sym} -200 100 0 1 {name=Vin value=0.5 savecurrent=false}
C {devices/gnd.sym} -200 130 0 0 {name=l3 lab=0}
C {devices/lab_pin.sym} -200 40 2 1 {name=p11 sig_type=std_logic lab=V_in}
C {devices/vsource.sym} -100 100 0 1 {name=Vdd value=1.8 savecurrent=false}
C {devices/gnd.sym} -100 130 0 0 {name=l4 lab=0}
C {devices/lab_pin.sym} -100 40 2 1 {name=p12 sig_type=std_logic lab=V_dd}
C {devices/vsource.sym} 0 100 0 1 {name=Vclk value="PULSE(0 1.8 0 100p 100p 100n 2u)" savecurrent=false}
C {devices/gnd.sym} 0 130 0 0 {name=l5 lab=0}
C {devices/lab_pin.sym} 0 40 2 1 {name=p13 sig_type=std_logic lab=CLK}
C {devices/vsource.sym} 100 100 0 1 {name=Vclkb value="PULSE(1.8 0 0 100p 100p 100n 2u)" savecurrent=false}
C {devices/gnd.sym} 100 130 0 0 {name=l6 lab=0}
C {devices/lab_pin.sym} 100 40 2 1 {name=p14 sig_type=std_logic lab=CLKB}
C {devices/vsource.sym} -200 250 0 1 {name=Vb3 value="PULSE(0 1.8 200n 100p 100p 1u 2u)" savecurrent=false}
C {devices/gnd.sym} -200 280 0 0 {name=l7 lab=0}
C {devices/lab_pin.sym} -200 190 2 1 {name=p15 sig_type=std_logic lab=B3}
C {devices/vsource.sym} -100 250 0 1 {name=Vb2 value="PULSE(0 1.8 400n 100p 100p 1u 2u)" savecurrent=false}
C {devices/gnd.sym} -100 280 0 0 {name=l8 lab=0}
C {devices/lab_pin.sym} -100 190 2 1 {name=p16 sig_type=std_logic lab=B2}
C {devices/vsource.sym} 0 250 0 1 {name=Vb1 value="PULSE(0 1.8 600n 100p 100p 1u 2u)" savecurrent=false}
C {devices/gnd.sym} 0 280 0 0 {name=l9 lab=0}
C {devices/lab_pin.sym} 0 190 2 1 {name=p17 sig_type=std_logic lab=B1}
C {devices/vsource.sym} 100 250 0 1 {name=Vb0 value="PULSE(0 1.8 800n 100p 100p 1u 2u)" savecurrent=false}
C {devices/gnd.sym} 100 280 0 0 {name=l10 lab=0}
C {devices/lab_pin.sym} 100 190 2 1 {name=p18 sig_type=std_logic lab=B0}
C {sky130_fd_pr/corner.sym} -170 -510 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code.sym} 200 -510 0 0 {name=s1 only_toplevel=false value="
.tran 1n 1.2u
.control
  run
  plot v(v_dac) v(b3)+2 v(b2)+4 v(b1)+6 v(b0)+8
.endc
"}
