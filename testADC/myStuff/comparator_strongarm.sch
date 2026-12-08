v {xschem version=3.4.8RC file_version=1.3}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=x1"
}
V {}
S {}
F {}
E {}
N 120 320 120 350 {lab=S_tail}
N 50 380 80 380 {lab=CLK_COMP}
N 120 410 120 440 {lab=GND}
N 120 380 150 380 {lab=GND}
N -80 140 -80 170 {lab=D1}
N -160 200 -120 200 {lab=VIP}
N -80 230 -80 260 {lab=S_tail}
N -80 200 -50 200 {lab=GND}
N 320 140 320 170 {lab=D2}
N 240 200 280 200 {lab=VIN}
N 320 230 320 260 {lab=S_tail}
N 320 200 350 200 {lab=GND}
N -80 -60 -80 -30 {lab=OUTN}
N -150 0 -120 0 {lab=OUTP}
N -80 30 -80 60 {lab=D1}
N -80 0 -50 0 {lab=GND}
N 320 -60 320 -30 {lab=OUTP}
N 250 0 280 0 {lab=OUTN}
N 320 30 320 60 {lab=D2}
N 320 0 350 0 {lab=GND}
N -80 -260 -80 -230 {lab=V_dd}
N -80 -170 -80 -140 {lab=OUTN}
N -150 -200 -120 -200 {lab=OUTP}
N -80 -200 -50 -200 {lab=V_dd}
N 320 -260 320 -230 {lab=V_dd}
N 320 -170 320 -140 {lab=OUTP}
N 250 -200 280 -200 {lab=OUTN}
N 320 -200 350 -200 {lab=V_dd}
N -280 -260 -280 -230 {lab=V_dd}
N -280 -170 -280 -140 {lab=OUTN}
N -350 -200 -320 -200 {lab=CLK_COMP}
N -280 -200 -250 -200 {lab=V_dd}
N 520 -260 520 -230 {lab=V_dd}
N 520 -170 520 -140 {lab=OUTP}
N 450 -200 480 -200 {lab=CLK_COMP}
N 520 -200 550 -200 {lab=V_dd}
N -280 -60 -280 -30 {lab=V_dd}
N -280 30 -280 60 {lab=D1}
N -350 0 -320 0 {lab=CLK_COMP}
N -280 0 -250 0 {lab=V_dd}
N 520 -60 520 -30 {lab=V_dd}
N 520 30 520 60 {lab=D2}
N 450 0 480 0 {lab=CLK_COMP}
N 520 0 550 0 {lab=V_dd}
N 0 380 50 380 {lab=CLK_COMP}
N 360 -140 400 -140 {lab=OUTP}
N -40 -140 0 -140 {lab=OUTN}
N 100 -280 100 -260 {lab=V_dd}
N 100 470 100 500 {lab=GND}
C {sky130_fd_pr/nfet_01v8.sym} 100 380 0 0 {name=M0
W=8
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} -100 200 0 0 {name=M1
W=4
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 300 200 0 0 {name=M2
W=4
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} -100 0 0 0 {name=M3
W=3
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet_01v8.sym} 300 0 0 0 {name=M4
W=3
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet_01v8.sym} -100 -200 0 0 {name=M5
W=6
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet_01v8.sym} 300 -200 0 0 {name=M6
W=6
L=0.15
nf=1 
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet_01v8.sym} -300 -200 0 0 {name=M7
W=2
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
C {sky130_fd_pr/pfet_01v8.sym} 500 -200 0 0 {name=M8
W=2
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
C {sky130_fd_pr/pfet_01v8.sym} -300 0 0 0 {name=M9
W=2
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
C {sky130_fd_pr/pfet_01v8.sym} 500 0 0 0 {name=M10
W=2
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
C {devices/ipin.sym} -160 200 0 0 {name=p1 lab=VIP}
C {devices/ipin.sym} 240 200 0 0 {name=p2 lab=VIN}
C {devices/ipin.sym} 0 380 0 0 {name=p3 lab=CLK_COMP}
C {devices/opin.sym} 400 -140 0 0 {name=p4 lab=OUTP}
C {devices/opin.sym} 0 -140 0 0 {name=p5 lab=OUTN}
C {devices/iopin.sym} 100 -280 1 0 {name=p6 lab=V_dd}
C {devices/iopin.sym} 100 500 3 0 {name=p7 lab=GND}
C {devices/lab_pin.sym} 120 320 1 0 {name=l1 sig_type=std_logic lab=S_tail}
C {devices/lab_pin.sym} 50 380 0 0 {name=l2 sig_type=std_logic lab=CLK_COMP}
C {devices/lab_pin.sym} 120 440 3 0 {name=l3 sig_type=std_logic lab=GND}
C {devices/lab_pin.sym} 150 380 2 0 {name=l4 sig_type=std_logic lab=GND}
C {devices/lab_pin.sym} -80 140 1 0 {name=l5 sig_type=std_logic lab=D1}
C {devices/lab_pin.sym} -80 260 3 0 {name=l6 sig_type=std_logic lab=S_tail}
C {devices/lab_pin.sym} -50 200 2 0 {name=l7 sig_type=std_logic lab=GND}
C {devices/lab_pin.sym} 320 140 1 0 {name=l8 sig_type=std_logic lab=D2}
C {devices/lab_pin.sym} 320 260 3 0 {name=l9 sig_type=std_logic lab=S_tail}
C {devices/lab_pin.sym} 350 200 2 0 {name=l10 sig_type=std_logic lab=GND}
C {devices/lab_pin.sym} -80 -60 1 0 {name=l11 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} -150 0 0 0 {name=l12 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} -80 60 3 0 {name=l13 sig_type=std_logic lab=D1}
C {devices/lab_pin.sym} -50 0 2 0 {name=l14 sig_type=std_logic lab=GND}
C {devices/lab_pin.sym} 320 -60 1 0 {name=l15 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} 250 0 0 0 {name=l16 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} 320 60 3 0 {name=l17 sig_type=std_logic lab=D2}
C {devices/lab_pin.sym} 350 0 2 0 {name=l18 sig_type=std_logic lab=GND}
C {devices/lab_pin.sym} -80 -260 1 0 {name=l19 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} -80 -140 3 0 {name=l20 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} -150 -200 0 0 {name=l21 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} -50 -200 2 0 {name=l22 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 320 -260 1 0 {name=l23 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 320 -140 3 0 {name=l24 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} 250 -200 0 0 {name=l25 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} 350 -200 2 0 {name=l26 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} -280 -260 1 0 {name=l27 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} -280 -140 3 0 {name=l28 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} -350 -200 0 0 {name=l29 sig_type=std_logic lab=CLK_COMP}
C {devices/lab_pin.sym} -250 -200 2 0 {name=l30 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 520 -260 1 0 {name=l31 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 520 -140 3 0 {name=l32 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} 450 -200 0 0 {name=l33 sig_type=std_logic lab=CLK_COMP}
C {devices/lab_pin.sym} 550 -200 2 0 {name=l34 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} -280 -60 1 0 {name=l35 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} -280 60 3 0 {name=l36 sig_type=std_logic lab=D1}
C {devices/lab_pin.sym} -350 0 0 0 {name=l37 sig_type=std_logic lab=CLK_COMP}
C {devices/lab_pin.sym} -250 0 2 0 {name=l38 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 520 -60 1 0 {name=l39 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 520 60 3 0 {name=l40 sig_type=std_logic lab=D2}
C {devices/lab_pin.sym} 450 0 0 0 {name=l41 sig_type=std_logic lab=CLK_COMP}
C {devices/lab_pin.sym} 550 0 2 0 {name=l42 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 360 -140 2 0 {name=l43 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} -40 -140 2 0 {name=l44 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} 100 -260 3 0 {name=l45 sig_type=std_logic lab=V_dd}
C {devices/lab_pin.sym} 100 470 1 0 {name=l46 sig_type=std_logic lab=GND}
N 700 40 700 70 {lab=V_dd}
N 700 130 700 160 {lab=0}
N 800 40 800 70 {lab=VIN}
N 800 130 800 160 {lab=0}
N 900 40 900 70 {lab=VIP}
N 900 130 900 160 {lab=0}
N 1000 40 1000 70 {lab=CLK_COMP}
N 1000 130 1000 160 {lab=0}
N 750 250 750 290 {lab=OUTP}
N 750 350 750 380 {lab=0}
N 850 250 850 290 {lab=OUTN}
N 850 350 850 380 {lab=0}
C {devices/vsource.sym} 700 100 0 1 {name=Vdd_sim value=1.8 only_toplevel=true savecurrent=false}
C {devices/gnd.sym} 700 160 0 0 {name=l_gnd1 only_toplevel=true lab=0}
C {devices/lab_pin.sym} 700 40 2 1 {name=p_vdd_sim only_toplevel=true sig_type=std_logic lab=V_dd}
C {devices/vsource.sym} 800 100 0 1 {name=Vref_sim value=0.9 only_toplevel=true savecurrent=false}
C {devices/gnd.sym} 800 160 0 0 {name=l_gnd2 only_toplevel=true lab=0}
C {devices/lab_pin.sym} 800 40 2 1 {name=p_vin_sim only_toplevel=true sig_type=std_logic lab=VIN}
C {devices/vsource.sym} 900 100 0 1 {name=Vip_sim value="PWL(0 0.85 45n 0.85 55n 0.95 100n 0.95)" only_toplevel=true savecurrent=false}
C {devices/gnd.sym} 900 160 0 0 {name=l_gnd3 only_toplevel=true lab=0}
C {devices/lab_pin.sym} 900 40 2 1 {name=p_vip_sim only_toplevel=true sig_type=std_logic lab=VIP}
C {devices/vsource.sym} 1000 100 0 1 {name=Vclk_sim value="PULSE(0 1.8 10n 100p 100p 10n 20n)" only_toplevel=true savecurrent=false}
C {devices/gnd.sym} 1000 160 0 0 {name=l_gnd4 only_toplevel=true lab=0}
C {devices/lab_pin.sym} 1000 40 2 1 {name=p_clk_sim only_toplevel=true sig_type=std_logic lab=CLK_COMP}
C {devices/capa.sym} 750 320 0 0 {name=Cload1_sim m=1 value=20f only_toplevel=true}
C {devices/lab_pin.sym} 750 250 1 0 {name=p_cl1_sim only_toplevel=true sig_type=std_logic lab=OUTP}
C {devices/gnd.sym} 750 380 0 0 {name=l_gnd5 only_toplevel=true lab=0}
C {devices/capa.sym} 850 320 0 0 {name=Cload2_sim m=1 value=20f only_toplevel=true}
C {devices/lab_pin.sym} 850 250 1 0 {name=p_cl2_sim only_toplevel=true sig_type=std_logic lab=OUTN}
C {devices/gnd.sym} 850 380 0 0 {name=l_gnd6 only_toplevel=true lab=0}
C {sky130_fd_pr/corner.sym} 700 -200 0 0 {name=CORNER_sim only_toplevel=true corner=tt}
C {devices/code.sym} 900 -200 0 0 {name=s1_sim only_toplevel=true value="
.tran 0.1n 100n
.control
  run
  plot v(clk_comp) v(vip) v(vin) v(outp) v(outn)
.endc
"}
