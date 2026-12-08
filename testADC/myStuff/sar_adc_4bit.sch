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
N -400 -200 -360 -200 {lab=V_in}
C {devices/ipin.sym} -400 -200 0 0 {name=p_V_in lab=V_in}
N -400 -150 -360 -150 {lab=V_ref}
C {devices/ipin.sym} -400 -150 0 0 {name=p_V_ref lab=V_ref}
N -400 -100 -360 -100 {lab=CLK_SYS}
C {devices/ipin.sym} -400 -100 0 0 {name=p_CLK_SYS lab=CLK_SYS}
N -400 -50 -360 -50 {lab=RST}
C {devices/ipin.sym} -400 -50 0 0 {name=p_RST lab=RST}
N -400 50 -360 50 {lab=V_dd}
C {devices/iopin.sym} -400 50 0 0 {name=p_V_dd lab=V_dd}
N -400 100 -360 100 {lab=GND}
C {devices/iopin.sym} -400 100 0 0 {name=p_GND lab=GND}
N 360 -150 400 -150 {lab=EOC}
C {devices/opin.sym} 400 -150 0 0 {name=p_EOC lab=EOC}
N 360 -100 400 -100 {lab=B3}
C {devices/opin.sym} 400 -100 0 0 {name=p_B3 lab=B3}
N 360 -50 400 -50 {lab=B2}
C {devices/opin.sym} 400 -50 0 0 {name=p_B2 lab=B2}
N 360 0 400 0 {lab=B1}
C {devices/opin.sym} 400 0 0 0 {name=p_B1 lab=B1}
N 360 50 400 50 {lab=B0}
C {devices/opin.sym} 400 50 0 0 {name=p_B0 lab=B0}
N 360 100 400 100 {lab=V_dac}
C {devices/opin.sym} 400 100 0 0 {name=p_V_dac lab=V_dac}
C {tg_switch.sym} -150 -200 0 0 {name=x_tg}
N -250 -220 -210 -220 {lab=V_in}
C {devices/lab_pin.sym} -250 -220 0 0 {name=p_tg_V_in sig_type=std_logic lab=V_in}
N -250 -200 -210 -200 {lab=SAMPLE}
C {devices/lab_pin.sym} -250 -200 0 0 {name=p_tg_SAMPLE sig_type=std_logic lab=SAMPLE}
N -250 -180 -210 -180 {lab=SAMPLE_B}
C {devices/lab_pin.sym} -250 -180 0 0 {name=p_tg_SAMPLE_B sig_type=std_logic lab=SAMPLE_B}
N -90 -220 -50 -220 {lab=V_dac}
C {devices/lab_pin.sym} -50 -220 2 0 {name=p_tg_V_dac sig_type=std_logic lab=V_dac}
N -150 -290 -150 -260 {lab=V_dd}
C {devices/lab_pin.sym} -150 -290 1 0 {name=p_tg_V_dd sig_type=std_logic lab=V_dd}
N -150 -140 -150 -110 {lab=GND}
C {devices/lab_pin.sym} -150 -110 3 0 {name=p_tg_GND sig_type=std_logic lab=GND}
C {cdac_4bit.sym} 150 -200 0 0 {name=x_dac}
N 50 -230 90 -230 {lab=B3}
C {devices/lab_pin.sym} 50 -230 0 0 {name=p_cdac_B3 sig_type=std_logic lab=B3}
N 50 -210 90 -210 {lab=B2}
C {devices/lab_pin.sym} 50 -210 0 0 {name=p_cdac_B2 sig_type=std_logic lab=B2}
N 50 -190 90 -190 {lab=B1}
C {devices/lab_pin.sym} 50 -190 0 0 {name=p_cdac_B1 sig_type=std_logic lab=B1}
N 50 -170 90 -170 {lab=B0}
C {devices/lab_pin.sym} 50 -170 0 0 {name=p_cdac_B0 sig_type=std_logic lab=B0}
N 210 -200 250 -200 {lab=V_dac}
C {devices/lab_pin.sym} 250 -200 2 0 {name=p_cdac_V_dac sig_type=std_logic lab=V_dac}
N 150 -130 150 -100 {lab=GND}
C {devices/lab_pin.sym} 150 -100 3 0 {name=p_cdac_GND sig_type=std_logic lab=GND}
C {comparator_strongarm.sym} -150 150 0 0 {name=x_comp}
N -260 120 -220 120 {lab=V_dac}
C {devices/lab_pin.sym} -260 120 0 0 {name=p_comp_V_dac sig_type=std_logic lab=V_dac}
N -260 150 -220 150 {lab=V_ref}
C {devices/lab_pin.sym} -260 150 0 0 {name=p_comp_V_ref sig_type=std_logic lab=V_ref}
N -260 180 -220 180 {lab=CLK_COMP}
C {devices/lab_pin.sym} -260 180 0 0 {name=p_comp_CLK_COMP sig_type=std_logic lab=CLK_COMP}
N -80 130 -40 130 {lab=COMP_OUT}
C {devices/lab_pin.sym} -40 130 2 0 {name=p_comp_COMP_OUT sig_type=std_logic lab=COMP_OUT}
N -80 170 -40 170 {lab=OUTN}
C {devices/lab_pin.sym} -40 170 2 0 {name=p_comp_OUTN sig_type=std_logic lab=OUTN}
N -150 40 -150 70 {lab=V_dd}
C {devices/lab_pin.sym} -150 40 1 0 {name=p_comp_V_dd sig_type=std_logic lab=V_dd}
N -150 230 -150 260 {lab=GND}
C {devices/lab_pin.sym} -150 260 3 0 {name=p_comp_GND sig_type=std_logic lab=GND}
C {sar_logic_4bit.sym} 150 150 0 0 {name=x_sar}
N 20 90 60 90 {lab=CLK_SYS}
C {devices/lab_pin.sym} 20 90 0 0 {name=p_sar_CLK_SYS sig_type=std_logic lab=CLK_SYS}
N 20 130 60 130 {lab=RST}
C {devices/lab_pin.sym} 20 130 0 0 {name=p_sar_RST sig_type=std_logic lab=RST}
N 20 170 60 170 {lab=COMP_OUT}
C {devices/lab_pin.sym} 20 170 0 0 {name=p_sar_COMP_OUT sig_type=std_logic lab=COMP_OUT}
N 240 80 280 80 {lab=SAMPLE}
C {devices/lab_pin.sym} 280 80 2 0 {name=p_sar_SAMPLE sig_type=std_logic lab=SAMPLE}
N 240 100 280 100 {lab=SAMPLE_B}
C {devices/lab_pin.sym} 280 100 2 0 {name=p_sar_SAMPLE_B sig_type=std_logic lab=SAMPLE_B}
N 240 120 280 120 {lab=CLK_COMP}
C {devices/lab_pin.sym} 280 120 2 0 {name=p_sar_CLK_COMP sig_type=std_logic lab=CLK_COMP}
N 240 140 280 140 {lab=B3}
C {devices/lab_pin.sym} 280 140 2 0 {name=p_sar_B3 sig_type=std_logic lab=B3}
N 240 160 280 160 {lab=B2}
C {devices/lab_pin.sym} 280 160 2 0 {name=p_sar_B2 sig_type=std_logic lab=B2}
N 240 180 280 180 {lab=B1}
C {devices/lab_pin.sym} 280 180 2 0 {name=p_sar_B1 sig_type=std_logic lab=B1}
N 240 200 280 200 {lab=B0}
C {devices/lab_pin.sym} 280 200 2 0 {name=p_sar_B0 sig_type=std_logic lab=B0}
N 240 220 280 220 {lab=EOC}
C {devices/lab_pin.sym} 280 220 2 0 {name=p_sar_EOC sig_type=std_logic lab=EOC}
N 150 10 150 40 {lab=V_dd}
C {devices/lab_pin.sym} 150 10 1 0 {name=p_sar_V_dd sig_type=std_logic lab=V_dd}
N 150 260 150 290 {lab=GND}
C {devices/lab_pin.sym} 150 290 3 0 {name=p_sar_GND sig_type=std_logic lab=GND}
