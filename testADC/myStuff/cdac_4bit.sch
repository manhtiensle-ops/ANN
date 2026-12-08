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
N 100 -30 200 -30 {lab=V_dac}
N 200 -30 300 -30 {lab=V_dac}
N 300 -30 400 -30 {lab=V_dac}
N 400 -30 500 -30 {lab=V_dac}
N 500 -30 560 -30 {lab=V_dac}
N 100 30 100 80 {lab=B3}
N 60 80 100 80 {lab=B3}
N 200 30 200 80 {lab=B2}
N 160 80 200 80 {lab=B2}
N 300 30 300 80 {lab=B1}
N 260 80 300 80 {lab=B1}
N 400 30 400 80 {lab=B0}
N 360 80 400 80 {lab=B0}
N 500 30 500 80 {lab=GND}
C {devices/opin.sym} 560 -30 0 0 {name=p5 lab=V_dac}
C {devices/ipin.sym} 60 80 0 0 {name=p1 lab=B3}
C {devices/ipin.sym} 160 80 0 0 {name=p2 lab=B2}
C {devices/ipin.sym} 260 80 0 0 {name=p3 lab=B1}
C {devices/ipin.sym} 360 80 0 0 {name=p4 lab=B0}
C {devices/iopin.sym} 500 80 0 0 {name=p6 lab=GND}
C {sky130_fd_pr/cap_mim_m3_1.sym} 100 0 0 0 {name=C3
model=cap_mim_m3_1
W=10
L=5
MF=8
m=8
spiceprefix=X
}
C {sky130_fd_pr/cap_mim_m3_1.sym} 200 0 0 0 {name=C2
model=cap_mim_m3_1
W=10
L=5
MF=4
m=4
spiceprefix=X
}
C {sky130_fd_pr/cap_mim_m3_1.sym} 300 0 0 0 {name=C1
model=cap_mim_m3_1
W=10
L=5
MF=2
m=2
spiceprefix=X
}
C {sky130_fd_pr/cap_mim_m3_1.sym} 400 0 0 0 {name=C0
model=cap_mim_m3_1
W=10
L=5
MF=1
m=1
spiceprefix=X
}
C {sky130_fd_pr/cap_mim_m3_1.sym} 500 0 0 0 {name=C_dummy
model=cap_mim_m3_1
W=10
L=5
MF=1
m=1
spiceprefix=X
}
