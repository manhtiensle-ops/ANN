v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -130 -60 -90 -60 {lab=V_in}
N -130 -20 -90 -20 {lab=V_ref}
N -130 20 -90 20 {lab=CLK_SYS}
N -130 60 -90 60 {lab=RST}
N 0 -130 0 -100 {lab=V_dd}
N 0 100 0 130 {lab=0}
N 90 -60 130 -60 {lab=EOC}
N 90 -30 130 -30 {lab=B3}
N 90 -10 130 -10 {lab=B2}
N 90 10 130 10 {lab=B1}
N 90 30 130 30 {lab=B0}
N 90 60 130 60 {lab=V_dac}
N -300 240 -300 270 {lab=V_dd}
N -300 330 -300 360 {lab=0}
N -200 240 -200 270 {lab=V_ref}
N -200 330 -200 360 {lab=0}
N 320 220 320 250 {lab=V_in}
N 320 310 320 340 {lab=0}
N 0 240 0 270 {lab=CLK_SYS}
N 0 330 0 360 {lab=0}
N 100 240 100 270 {lab=RST}
N 100 330 100 360 {lab=0}
C {sar_adc_4bit_flat.sym} 0 0 0 0 {name=x_adc}
C {devices/lab_pin.sym} -130 -60 0 0 {name=p_adc_V_in sig_type=std_logic lab=V_in}
C {devices/lab_pin.sym} -130 -20 0 0 {name=p_adc_V_ref sig_type=std_logic lab=V_ref}
C {devices/lab_pin.sym} -130 20 0 0 {name=p_adc_CLK_SYS sig_type=std_logic lab=CLK_SYS}
C {devices/lab_pin.sym} -130 60 0 0 {name=p_adc_RST sig_type=std_logic lab=RST}
C {devices/lab_pin.sym} 0 -130 1 0 {name=p_adc_V_dd sig_type=std_logic lab=V_dd}
C {devices/gnd.sym} 0 130 0 0 {name=l_gnd_adc lab=0}
C {devices/lab_pin.sym} 130 -60 2 0 {name=p_adc_EOC sig_type=std_logic lab=EOC}
C {devices/lab_pin.sym} 130 -30 2 0 {name=p_adc_B3 sig_type=std_logic lab=B3}
C {devices/lab_pin.sym} 130 -10 2 0 {name=p_adc_B2 sig_type=std_logic lab=B2}
C {devices/lab_pin.sym} 130 10 2 0 {name=p_adc_B1 sig_type=std_logic lab=B1}
C {devices/lab_pin.sym} 130 30 2 0 {name=p_adc_B0 sig_type=std_logic lab=B0}
C {devices/lab_pin.sym} 130 60 2 0 {name=p_adc_V_dac sig_type=std_logic lab=V_dac}
C {devices/vsource.sym} -300 300 0 1 {name=Vdd value=1.8 savecurrent=false}
C {devices/lab_pin.sym} -300 240 2 1 {name=p_vdd sig_type=std_logic lab=V_dd}
C {devices/gnd.sym} -300 360 0 0 {name=l_gnd_vdd lab=0}
C {devices/vsource.sym} -200 300 0 1 {name=Vref value=0.9 savecurrent=false}
C {devices/lab_pin.sym} -200 240 2 1 {name=p_vref sig_type=std_logic lab=V_ref}
C {devices/gnd.sym} -200 360 0 0 {name=l_gnd_vref lab=0}
C {devices/vsource.sym} 320 280 0 1 {name=Vin value="SIN(0.9 0.85 200k)" savecurrent=false}
C {devices/lab_pin.sym} 320 220 2 1 {name=p_vin sig_type=std_logic lab=V_in}
C {devices/gnd.sym} 320 340 0 0 {name=l_gnd_vin lab=0}
C {devices/vsource.sym} 0 300 0 1 {name=Vclk value="PULSE(0 1.8 0 100p 100p 25n 50n)" savecurrent=false}
C {devices/lab_pin.sym} 0 240 2 1 {name=p_vclk sig_type=std_logic lab=CLK_SYS}
C {devices/gnd.sym} 0 360 0 0 {name=l_gnd_vclk lab=0}
C {devices/vsource.sym} 100 300 0 1 {name=Vrst value="PWL(0 1.8 15n 1.8 20n 0)" savecurrent=false}
C {devices/lab_pin.sym} 100 240 2 1 {name=p_vrst sig_type=std_logic lab=RST}
C {devices/gnd.sym} 100 360 0 0 {name=l_gnd_vrst lab=0}
C {sky130_fd_pr/corner.sym} -300 -350 0 0 {name=CORNER only_toplevel=false corner=tt}
C {devices/code.sym} 0 -350 0 0 {name=s1 only_toplevel=false value="
.include /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice
.tran 0.5n 6u
.save v(v_in) v(v_dac) v(eoc) v(b3) v(b2) v(b1) v(b0) v(clk_sys) v(rst)
.control
  run
  wrdata tb_sar_adc_4bit_flat.txt v(v_in) v(v_dac) v(eoc) v(b3) v(b2) v(b1) v(b0)
  plot v(v_in) v(v_dac) v(eoc)+2
  plot v(b3)+6 v(b2)+4 v(b1)+2 v(b0)
.endc
"}
