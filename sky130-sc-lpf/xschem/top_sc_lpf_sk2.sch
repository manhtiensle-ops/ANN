v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -615 -270 735 -270 {dash=3}
L 4 735 -270 735 235 {dash=3}
L 4 735 235 -615 235 {dash=3}
L 4 -615 235 -615 -270 {dash=3}
T {2nd-Order Switched-Capacitor Sallen-Key LPF (top_sc_lpf_sk2 -- Single 5T-OTA)} -585 -236 0 0 0.36 0.36 {font=Sans style=bold}
T {f_clk = 10 MHz | CS1=CS2=100 fF, CA=1000 fF, CB=500 fF (Q=0.707) | fc_SC2 = 177.63 kHz | Single 5T-OTA (AOL=41.6 dB)} -585 -198 0 0 0.23 0.23 {layer=4}
C {devices/iopin.sym} -500 -135 0 1 {name=p_vdd lab=VDD}
C {devices/iopin.sym} -500 -95 0 1 {name=p_vss lab=VSS}
C {devices/ipin.sym} -530 40 0 0 {name=p_clk lab=CLK}
C {non_overlap_clk.sym} -360 40 0 0 {name=XCLK}
C {devices/lab_pin.sym} -360 -65 0 0 {name=l_clk_vdd lab=VDD}
C {devices/lab_pin.sym} -360 145 0 0 {name=l_clk_vss lab=VSS}
C {devices/ipin.sym} -205 -100 0 0 {name=p_vin lab=VIN}
C {sc_sk2_core.sym} 25 20 0 0 {name=XSC_SK2}
C {devices/lab_pin.sym} 25 -100 0 0 {name=l_sc_vdd lab=VDD}
C {devices/lab_pin.sym} 25 140 0 0 {name=l_sc_vss lab=VSS}
C {ota_5t.sym} 465 10 0 0 {name=XOTA}
C {devices/lab_pin.sym} 465 -90 0 0 {name=l_ota_vdd lab=VDD}
C {devices/lab_pin.sym} 465 110 0 0 {name=l_ota_vss lab=VSS}
C {devices/ipin.sym} 300 115 0 0 {name=p_ib lab=IBIAS}
C {devices/opin.sym} 675 0 0 0 {name=p_vout lab=VOUT}
N -530 40 -495 40 {}
N -205 -100 -145 -100 {}
N -145 -100 -145 -20 {}
N -145 -20 -120 -20 {}
N -225 -5 -170 -5 {lab=PHI1}
N -170 -5 -170 8 {}
N -170 8 -120 8 {}
N -225 25 -185 25 {lab=PHI1_B}
N -185 25 -185 34 {}
N -185 34 -120 34 {}
N -225 55 -185 55 {lab=PHI2}
N -185 55 -185 60 {}
N -185 60 -120 60 {}
N -225 85 -170 85 {lab=PHI2_B}
N -170 85 -170 86 {}
N -170 86 -120 86 {}
N 170 -20 350 -20 {lab=VB}
N 300 115 325 115 {}
N 325 55 325 115 {}
N 325 55 350 55 {}
N 580 0 615 0 {lab=VOUT}
N 615 0 675 0 {}
N 615 0 615 175 {}
N 205 175 235 175 {}
N 235 175 615 175 {}
N 235 20 235 175 {}
N 235 20 350 20 {}
N 205 55 205 175 {}
N 170 55 205 55 {}
