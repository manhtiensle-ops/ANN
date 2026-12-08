v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -110 -230 -70 -230 {lab=VIP}
N -110 -200 -70 -200 {lab=VIN}
N -110 -170 -70 -170 {lab=CLK_COMP}
N 70 -220 110 -220 {lab=OUTP}
N 70 -180 110 -180 {lab=OUTN}
N 0 -320 0 -280 {lab=V_dd}
N 0 -120 0 -80 {lab=0}
N 180 -250 180 -210 {lab=OUTP}
N 180 -150 180 -120 {lab=0}
N 260 -250 260 -210 {lab=OUTN}
N 260 -150 260 -120 {lab=0}
N -200 40 -200 70 {lab=V_dd}
N -200 130 -200 160 {lab=0}
N -100 40 -100 70 {lab=VIN}
N -100 130 -100 160 {lab=0}
N 0 40 0 70 {lab=VIP}
N 0 130 0 160 {lab=0}
N 100 40 100 70 {lab=CLK_COMP}
N 100 130 100 160 {lab=0}
C {comparator_strongarm.sym} 0 -200 0 0 {name=x1}
C {devices/lab_pin.sym} -110 -230 0 0 {name=p_in1 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -110 -200 0 0 {name=p_in2 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -110 -170 0 0 {name=p_in3 sig_type=std_logic lab=CLK_COMP}
C {devices/lab_pin.sym} 110 -220 2 0 {name=p_out1 sig_type=std_logic lab=OUTP}
C {devices/lab_pin.sym} 110 -180 2 0 {name=p_out2 sig_type=std_logic lab=OUTN}
C {devices/lab_pin.sym} 0 -320 1 0 {name=p_pwr sig_type=std_logic lab=V_dd}
C {devices/gnd.sym} 0 -80 0 0 {name=l_gnd lab=0}
C {devices/capa.sym} 180 -180 0 0 {name=Cload1
m=1
value=20f
footprint=1206
device="ceramic capacitor"}
C {devices/lab_pin.sym} 180 -250 1 0 {name=p_cl1 sig_type=std_logic lab=OUTP}
C {devices/gnd.sym} 180 -120 0 0 {name=l_cl1 lab=0}
C {devices/capa.sym} 260 -180 0 0 {name=Cload2
m=1
value=20f
footprint=1206
device="ceramic capacitor"}
C {devices/lab_pin.sym} 260 -250 1 0 {name=p_cl2 sig_type=std_logic lab=OUTN}
C {devices/gnd.sym} 260 -120 0 0 {name=l_cl2 lab=0}
C {devices/vsource.sym} -200 100 0 1 {name=Vdd value=1.8 savecurrent=false}
C {devices/gnd.sym} -200 160 0 0 {name=l_src1 lab=0}
C {devices/lab_pin.sym} -200 40 2 1 {name=p_src1 sig_type=std_logic lab=V_dd}
C {devices/vsource.sym} -100 100 0 1 {name=Vref value=0.9 savecurrent=false}
C {devices/gnd.sym} -100 160 0 0 {name=l_src2 lab=0}
C {devices/lab_pin.sym} -100 40 2 1 {name=p_src2 sig_type=std_logic lab=VIN}
C {devices/vsource.sym} 0 100 0 1 {name=Vip value="PWL(0 0.85 45n 0.85 55n 0.95 100n 0.95)" savecurrent=false}
C {devices/gnd.sym} 0 160 0 0 {name=l_src3 lab=0}
C {devices/lab_pin.sym} 0 40 2 1 {name=p_src3 sig_type=std_logic lab=VIP}
C {devices/vsource.sym} 100 100 0 1 {name=Vclk value="PULSE(0 1.8 10n 100p 100p 10n 20n)" savecurrent=false}
C {devices/gnd.sym} 100 160 0 0 {name=l_src4 lab=0}
C {devices/lab_pin.sym} 100 40 2 1 {name=p_src4 sig_type=std_logic lab=CLK_COMP}
C {sky130_fd_pr/corner.sym} -170 -510 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code.sym} 200 -510 0 0 {name=s1 only_toplevel=false value="
.tran 0.1n 100n
.control
  run
  plot v(clk_comp) v(vip) v(vin) v(outp) v(outn)
.endc
"}
