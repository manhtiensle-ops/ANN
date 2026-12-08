v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -725 -345 1180 -345 {dash=3}
L 4 1180 -345 1180 300 {dash=3}
L 4 1180 300 -725 300 {dash=3}
L 4 -725 300 -725 -345 {dash=3}
T {Block 3 (Upgrade): 2nd-Order SC Sallen-Key MIM Core (sc_sk2_core)} -695 -312 0 0 0.38 0.38 {font=Sans style=bold}
T {CS1 = CS2 = 100 fF (1x MIM) | CA = 1000 fF (10x, Top=VA, Bot=VOUT) | CB = 500 fF (5x) | W/2 Dummy Cancellation on VA & VB} -695 -275 0 0 0.24 0.24 {layer=4}
C {devices/iopin.sym} -620 -220 0 1 {name=p_vdd lab=VDD}
C {devices/iopin.sym} -620 -180 0 1 {name=p_vss lab=VSS}
C {devices/ipin.sym} -620 90 0 0 {name=p_clk0 lab=PHI1}
C {devices/ipin.sym} -620 130 0 0 {name=p_clk1 lab=PHI1_B}
C {devices/ipin.sym} -620 170 0 0 {name=p_clk2 lab=PHI2}
C {devices/ipin.sym} -620 210 0 0 {name=p_clk3 lab=PHI2_B}
C {devices/ipin.sym} -590 0 0 0 {name=p_vin lab=VIN}
C {tg_switch.sym} -450 0 0 0 {name=XTG1}
C {devices/lab_pin.sym} -482 -68 0 0 {name=l_tg1_pb lab=PHI1_B}
C {devices/lab_pin.sym} -418 -68 0 1 {name=l_tg1_vdd lab=VDD}
C {devices/lab_pin.sym} -482 68 0 0 {name=l_tg1_p lab=PHI1}
C {devices/lab_pin.sym} -418 68 0 1 {name=l_tg1_vss lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} -275 125 0 0 {name=CS1 model=cap_mim_m3_1 W=4.85 L=9.85 MF=1}
C {devices/lab_pin.sym} -275 200 0 0 {name=l_cs1_vss lab=VSS}
C {tg_switch.sym} -100 0 0 0 {name=XTG2}
C {devices/lab_pin.sym} -132 -68 0 0 {name=l_tg2_pb lab=PHI2_B}
C {devices/lab_pin.sym} -68 -68 0 1 {name=l_tg2_vdd lab=VDD}
C {devices/lab_pin.sym} -132 68 0 0 {name=l_tg2_p lab=PHI2}
C {devices/lab_pin.sym} -68 68 0 1 {name=l_tg2_vss lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} 100 125 0 0 {name=CA model=cap_mim_m3_1 W=4.85 L=9.85 MF=10}
C {devices/ipin.sym} 1110 250 0 1 {name=p_vout lab=VOUT}
C {tg_dummy.sym} 95 -165 0 0 {name=XDUM_A2}
C {devices/lab_pin.sym} 65 -229 0 0 {name=l_da2_gp lab=PHI2}
C {devices/lab_pin.sym} 125 -229 0 1 {name=l_da2_vdd lab=VDD}
C {devices/lab_pin.sym} 65 -101 0 0 {name=l_da2_gn lab=PHI2_B}
C {devices/lab_pin.sym} 125 -101 0 1 {name=l_da2_vss lab=VSS}
C {tg_dummy.sym} 315 -165 0 0 {name=XDUM_A1}
C {devices/lab_pin.sym} 285 -229 0 0 {name=l_da1_gp lab=PHI1}
C {devices/lab_pin.sym} 345 -229 0 1 {name=l_da1_vdd lab=VDD}
C {devices/lab_pin.sym} 285 -101 0 0 {name=l_da1_gn lab=PHI1_B}
C {devices/lab_pin.sym} 345 -101 0 1 {name=l_da1_vss lab=VSS}
C {tg_switch.sym} 430 0 0 0 {name=XTG3}
C {devices/lab_pin.sym} 398 -68 0 0 {name=l_tg3_pb lab=PHI1_B}
C {devices/lab_pin.sym} 462 -68 0 1 {name=l_tg3_vdd lab=VDD}
C {devices/lab_pin.sym} 398 68 0 0 {name=l_tg3_p lab=PHI1}
C {devices/lab_pin.sym} 462 68 0 1 {name=l_tg3_vss lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} 600 125 0 0 {name=CS2 model=cap_mim_m3_1 W=4.85 L=9.85 MF=1}
C {devices/lab_pin.sym} 600 200 0 0 {name=l_cs2_vss lab=VSS}
C {tg_switch.sym} 770 0 0 0 {name=XTG4}
C {devices/lab_pin.sym} 738 -68 0 0 {name=l_tg4_pb lab=PHI2_B}
C {devices/lab_pin.sym} 802 -68 0 1 {name=l_tg4_vdd lab=VDD}
C {devices/lab_pin.sym} 738 68 0 0 {name=l_tg4_p lab=PHI2}
C {devices/lab_pin.sym} 802 68 0 1 {name=l_tg4_vss lab=VSS}
C {sky130_fd_pr/cap_mim_m3_1.sym} 940 125 0 0 {name=CB model=cap_mim_m3_1 W=4.85 L=9.85 MF=5}
C {devices/lab_pin.sym} 940 200 0 0 {name=l_cb_vss lab=VSS}
C {tg_dummy.sym} 975 -165 0 0 {name=XDUM_B}
C {devices/lab_pin.sym} 945 -229 0 0 {name=l_db_gp lab=PHI2}
C {devices/lab_pin.sym} 1005 -229 0 1 {name=l_db_vdd lab=VDD}
C {devices/lab_pin.sym} 945 -101 0 0 {name=l_db_gn lab=PHI2_B}
C {devices/lab_pin.sym} 1005 -101 0 1 {name=l_db_vss lab=VSS}
C {devices/opin.sym} 1110 0 0 0 {name=p_vb lab=VB}
N -620 90 -575 90 {lab=PHI1}
N -620 130 -575 130 {lab=PHI1_B}
N -620 170 -575 170 {lab=PHI2}
N -620 210 -575 210 {lab=PHI2_B}
N -590 0 -538 0 {}
N -362 0 -275 0 {lab=V_CS1}
N -275 0 -188 0 {}
N -275 0 -275 95 {}
N -275 155 -275 200 {}
N -12 0 10 0 {lab=VA}
N 10 0 100 0 {}
N 100 0 230 0 {}
N 230 0 342 0 {}
N 100 0 100 95 {}
N 100 155 100 250 {}
N 100 250 1110 250 {lab=VOUT}
N 10 -165 10 0 {}
N 230 -165 230 0 {}
N 518 0 600 0 {lab=V_CS2}
N 600 0 682 0 {}
N 600 0 600 95 {}
N 600 155 600 200 {}
N 858 0 890 0 {lab=VB}
N 890 0 940 0 {}
N 940 0 1110 0 {}
N 940 0 940 95 {}
N 940 155 940 200 {}
N 890 -165 890 0 {}
