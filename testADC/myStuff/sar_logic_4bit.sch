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
N -300 -200 -200 -200 {lab=CLK_SYS}
C {devices/ipin.sym} -300 -200 0 0 {name=p1 lab=CLK_SYS}
C {devices/res.sym} -170 -200 1 0 {name=R_CLK_SYS value=1e12}
C {devices/gnd.sym} -140 -200 1 0 {name=l_CLK_SYS lab=0}
N -300 -150 -200 -150 {lab=RST}
C {devices/ipin.sym} -300 -150 0 0 {name=p2 lab=RST}
C {devices/res.sym} -170 -150 1 0 {name=R_RST value=1e12}
C {devices/gnd.sym} -140 -150 1 0 {name=l_RST lab=0}
N -300 -100 -200 -100 {lab=COMP_OUT}
C {devices/ipin.sym} -300 -100 0 0 {name=p3 lab=COMP_OUT}
C {devices/res.sym} -170 -100 1 0 {name=R_COMP_OUT value=1e12}
C {devices/gnd.sym} -140 -100 1 0 {name=l_COMP_OUT lab=0}
N -300 -50 -200 -50 {lab=V_dd}
C {devices/iopin.sym} -300 -50 0 0 {name=p12 lab=V_dd}
C {devices/res.sym} -170 -50 1 0 {name=R_V_dd value=1e12}
C {devices/gnd.sym} -140 -50 1 0 {name=l_V_dd lab=0}
N -300 0 -200 0 {lab=GND}
C {devices/iopin.sym} -300 0 0 0 {name=p13 lab=GND}
C {devices/res.sym} -170 0 1 0 {name=R_GND value=1e12}
C {devices/gnd.sym} -140 0 1 0 {name=l_GND lab=0}
N 200 -200 300 -200 {lab=SAMPLE}
C {devices/opin.sym} 300 -200 0 0 {name=p4 lab=SAMPLE}
C {devices/res.sym} 170 -200 1 0 {name=R_SAMPLE value=1e12}
C {devices/gnd.sym} 140 -200 3 0 {name=l_SAMPLE lab=0}
N 200 -150 300 -150 {lab=SAMPLE_B}
C {devices/opin.sym} 300 -150 0 0 {name=p5 lab=SAMPLE_B}
C {devices/res.sym} 170 -150 1 0 {name=R_SAMPLE_B value=1e12}
C {devices/gnd.sym} 140 -150 3 0 {name=l_SAMPLE_B lab=0}
N 200 -100 300 -100 {lab=CLK_COMP}
C {devices/opin.sym} 300 -100 0 0 {name=p6 lab=CLK_COMP}
C {devices/res.sym} 170 -100 1 0 {name=R_CLK_COMP value=1e12}
C {devices/gnd.sym} 140 -100 3 0 {name=l_CLK_COMP lab=0}
N 200 -50 300 -50 {lab=B3}
C {devices/opin.sym} 300 -50 0 0 {name=p7 lab=B3}
C {devices/res.sym} 170 -50 1 0 {name=R_B3 value=1e12}
C {devices/gnd.sym} 140 -50 3 0 {name=l_B3 lab=0}
N 200 0 300 0 {lab=B2}
C {devices/opin.sym} 300 0 0 0 {name=p8 lab=B2}
C {devices/res.sym} 170 0 1 0 {name=R_B2 value=1e12}
C {devices/gnd.sym} 140 0 3 0 {name=l_B2 lab=0}
N 200 50 300 50 {lab=B1}
C {devices/opin.sym} 300 50 0 0 {name=p9 lab=B1}
C {devices/res.sym} 170 50 1 0 {name=R_B1 value=1e12}
C {devices/gnd.sym} 140 50 3 0 {name=l_B1 lab=0}
N 200 100 300 100 {lab=B0}
C {devices/opin.sym} 300 100 0 0 {name=p10 lab=B0}
C {devices/res.sym} 170 100 1 0 {name=R_B0 value=1e12}
C {devices/gnd.sym} 140 100 3 0 {name=l_B0 lab=0}
N 200 150 300 150 {lab=EOC}
C {devices/opin.sym} 300 150 0 0 {name=p11 lab=EOC}
C {devices/res.sym} 170 150 1 0 {name=R_EOC value=1e12}
C {devices/gnd.sym} 140 150 3 0 {name=l_EOC lab=0}
C {devices/code.sym} 0 0 0 0 {name=s1 only_toplevel=false value="
.include /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice

* Invert RST and CLK_SYS
Xinv_rst RST GND GND V_dd V_dd RST_B sky130_fd_sc_hd__inv_1
Xinv_clk CLK_SYS GND GND V_dd V_dd CLK_B sky130_fd_sc_hd__inv_1

* 6-state ring counter: Q0 (SAMPLE), Q1, Q2, Q3, Q4, Q5 (EOC)
Xinv_q5 EOC GND GND V_dd V_dd Q5_B sky130_fd_sc_hd__inv_1
Xff0 CLK_SYS Q5_B RST_B GND GND V_dd V_dd SAMPLE_B sky130_fd_sc_hd__dfrtp_1
Xinv_q0 SAMPLE_B GND GND V_dd V_dd SAMPLE sky130_fd_sc_hd__inv_1

Xff1 CLK_SYS SAMPLE RST_B GND GND V_dd V_dd Q1 sky130_fd_sc_hd__dfrtp_1
Xff2 CLK_SYS Q1 RST_B GND GND V_dd V_dd Q2 sky130_fd_sc_hd__dfrtp_1
Xff3 CLK_SYS Q2 RST_B GND GND V_dd V_dd Q3 sky130_fd_sc_hd__dfrtp_1
Xff4 CLK_SYS Q3 RST_B GND GND V_dd V_dd Q4 sky130_fd_sc_hd__dfrtp_1
Xff5 CLK_SYS Q4 RST_B GND GND V_dd V_dd EOC sky130_fd_sc_hd__dfrtp_1

* CLK_COMP logic: Active in cycles 1..4 during CLK_B (when CLK_SYS is low)
Xnor_q0_q5 SAMPLE EOC GND GND V_dd V_dd NOT_Q0_OR_Q5 sky130_fd_sc_hd__nor2_1
Xmux_clk_comp GND CLK_B NOT_Q0_OR_Q5 GND GND V_dd V_dd CLK_COMP sky130_fd_sc_hd__mux2_1

* Bit 3 slice (Trial in Q1):
Xmux_dhold3 B3_REG GND SAMPLE GND GND V_dd V_dd D_HOLD3 sky130_fd_sc_hd__mux2_1
Xmux_d3 D_HOLD3 COMP_OUT Q1 GND GND V_dd V_dd D3 sky130_fd_sc_hd__mux2_1
Xff_b3 CLK_SYS D3 RST_B GND GND V_dd V_dd B3_REG sky130_fd_sc_hd__dfrtp_1
Xmux_b3_cand B3_REG V_dd Q1 GND GND V_dd V_dd B3_CAND sky130_fd_sc_hd__mux2_1
Xmux_b3 B3_CAND GND SAMPLE GND GND V_dd V_dd B3 sky130_fd_sc_hd__mux2_1

* Bit 2 slice (Trial in Q2):
Xmux_dhold2 B2_REG GND SAMPLE GND GND V_dd V_dd D_HOLD2 sky130_fd_sc_hd__mux2_1
Xmux_d2 D_HOLD2 COMP_OUT Q2 GND GND V_dd V_dd D2 sky130_fd_sc_hd__mux2_1
Xff_b2 CLK_SYS D2 RST_B GND GND V_dd V_dd B2_REG sky130_fd_sc_hd__dfrtp_1
Xmux_b2_cand B2_REG V_dd Q2 GND GND V_dd V_dd B2_CAND sky130_fd_sc_hd__mux2_1
Xmux_b2 B2_CAND GND SAMPLE GND GND V_dd V_dd B2 sky130_fd_sc_hd__mux2_1

* Bit 1 slice (Trial in Q3):
Xmux_dhold1 B1_REG GND SAMPLE GND GND V_dd V_dd D_HOLD1 sky130_fd_sc_hd__mux2_1
Xmux_d1 D_HOLD1 COMP_OUT Q3 GND GND V_dd V_dd D1 sky130_fd_sc_hd__mux2_1
Xff_b1 CLK_SYS D1 RST_B GND GND V_dd V_dd B1_REG sky130_fd_sc_hd__dfrtp_1
Xmux_b1_cand B1_REG V_dd Q3 GND GND V_dd V_dd B1_CAND sky130_fd_sc_hd__mux2_1
Xmux_b1 B1_CAND GND SAMPLE GND GND V_dd V_dd B1 sky130_fd_sc_hd__mux2_1

* Bit 0 slice (Trial in Q4):
Xmux_dhold0 B0_REG GND SAMPLE GND GND V_dd V_dd D_HOLD0 sky130_fd_sc_hd__mux2_1
Xmux_d0 D_HOLD0 COMP_OUT Q4 GND GND V_dd V_dd D0 sky130_fd_sc_hd__mux2_1
Xff_b0 CLK_SYS D0 RST_B GND GND V_dd V_dd B0_REG sky130_fd_sc_hd__dfrtp_1
Xmux_b0_cand B0_REG V_dd Q4 GND GND V_dd V_dd B0_CAND sky130_fd_sc_hd__mux2_1
Xmux_b0 B0_CAND GND SAMPLE GND GND V_dd V_dd B0 sky130_fd_sc_hd__mux2_1
"}
