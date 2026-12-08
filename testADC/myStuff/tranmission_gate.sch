v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 190 -130 250 -130 {lab=CLKB}
N 180 -240 260 -240 {lab=CLK}
N 40 -210 140 -210 {lab=V_in}
N 40 -210 40 -160 {lab=V_in}
N 40 -160 150 -160 {lab=V_in}
N 140 -270 380 -270 {lab=V_out}
N 380 -270 380 -100 {lab=V_out}
N 150 -100 380 -100 {lab=V_out}
N 90 -240 140 -240 {lab=0}
N 10 -130 150 -130 {lab=V_dd}
N 10 -340 10 -130 {lab=V_dd}
N -40 -190 40 -190 {lab=V_in}
N 380 -180 500 -180 {lab=V_out}
N 10 -340 20 -340 {lab=V_dd}
N 0 -340 20 -340 {lab=V_dd}
C {sky130_fd_pr/pfet_01v8_nf.sym} 170 -130 0 1 {name=M2
W=2.5
L=0.15
nf=1
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 160 -240 2 0 {name=M1
W=1
L=0.15
nf=1 
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {ipin.sym} -40 -190 0 0 {name=p1 lab=V_in}
C {opin.sym} 500 -180 0 0 {name=p2 lab=V_out}
C {lab_pin.sym} 0 -340 0 0 {name=p3 sig_type=std_logic lab=V_dd}
C {ipin.sym} 250 -240 0 1 {name=p4 lab=CLK}
C {ipin.sym} 240 -130 0 1 {name=p5 lab=CLKB}
C {gnd.sym} 90 -240 0 0 {name=l2 lab=0}
C {capa.sym} 460 -150 0 0 {name=C1
m=1
value=1.6p
footprint=1206
device="ceramic capacitor"}
C {vsource.sym} -180 -320 0 1 {name=V1 value=1.8 savecurrent=false}
C {gnd.sym} -180 -290 0 0 {name=l1 lab=0}
C {lab_pin.sym} -180 -350 2 1 {name=p6 sig_type=std_logic lab=V_dd}
C {vsource.sym} -280 -320 0 1 {name=V2 value="SIN(0.9 0.9 500k)" savecurrent=false}
C {vsource.sym} -150 -90 0 1 {name=V3 value="PULSE(1.8 0 0 100p 100p 99.9n 200n)" savecurrent=false}
C {vsource.sym} -260 -190 0 1 {name=V4 value="PULSE(0 1.8 0 100p 100p 99.9n 200n)" savecurrent=false}
C {gnd.sym} -280 -290 0 0 {name=l3 lab=0}
C {gnd.sym} -150 -60 0 0 {name=l4 lab=0}
C {gnd.sym} -260 -160 0 0 {name=l5 lab=0}
C {ipin.sym} -280 -350 0 0 {name=p7 lab=V_in}
C {ipin.sym} -260 -220 0 0 {name=p8 lab=CLK}
C {ipin.sym} -150 -120 0 0 {name=p9 lab=CLKB}
C {gnd.sym} 460 -120 0 0 {name=l6 lab=0}
C {code_shown.sym} 430 -490 0 0 {name=s1 only_toplevel=false value="
.tran 1n 2u
.save v(v_in) v(v_out) v(clk) v(clkb)
.control
  run
  plot v(v_in) v(v_out) v(clk)+2
.endc
"}
C {sky130_fd_pr/corner.sym} -170 -510 0 0 {name=CORNER only_toplevel=false corner=tt}
