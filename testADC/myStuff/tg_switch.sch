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
N 40 -210 140 -210 {lab=V_in}
N 40 -210 40 -160 {lab=V_in}
N 40 -160 150 -160 {lab=V_in}
N -40 -210 40 -210 {lab=V_in}
N 140 -270 380 -270 {lab=V_out}
N 380 -270 380 -100 {lab=V_out}
N 150 -100 380 -100 {lab=V_out}
N 380 -190 460 -190 {lab=V_out}
N 180 -240 260 -240 {lab=CLK}
N 190 -130 260 -130 {lab=CLKB}
N 50 -130 150 -130 {lab=V_dd}
N 50 -320 50 -130 {lab=V_dd}
N 90 -240 140 -240 {lab=GND}
N 90 -240 90 -50 {lab=GND}
C {devices/ipin.sym} -40 -210 0 0 {name=p1 lab=V_in}
C {devices/ipin.sym} 260 -240 0 1 {name=p2 lab=CLK}
C {devices/ipin.sym} 260 -130 0 1 {name=p3 lab=CLKB}
C {devices/opin.sym} 460 -190 0 0 {name=p4 lab=V_out}
C {devices/iopin.sym} 50 -320 0 0 {name=p5 lab=V_dd}
C {devices/iopin.sym} 90 -50 0 0 {name=p6 lab=GND}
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
