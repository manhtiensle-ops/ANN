import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('/headless/ANN/testADC/myStuff/tb_sar_adc_4bit_flat.txt')
t = data[:, 0] * 1e6 # us
vin = data[:, 1]
vdac = data[:, 3]
eoc = data[:, 5]
b3 = data[:, 7]
b2 = data[:, 9]
b1 = data[:, 11]
b0 = data[:, 13]

fig, axs = plt.subplots(4, 1, figsize=(12, 10), sharex=False, gridspec_kw={'height_ratios': [2, 2, 2.5, 1.5]})

# Plot 1: Full 0 - 6 us overview
axs[0].plot(t, vin, label='V_in (200kHz sine)', color='#1f77b4', linewidth=1.5)
axs[0].plot(t, vdac, label='V_dac (top-plate)', color='#ff7f0e', alpha=0.7, linewidth=0.8)
axs[0].axhline(0.9, color='gray', linestyle='--', label='V_ref (0.9V)', alpha=0.8)
axs[0].set_ylabel('Voltage (V)')
axs[0].set_title('4-bit Charge-Redistribution SAR ADC — Full Transient (6 µs)', fontsize=12, fontweight='bold')
axs[0].set_xlim([0, 6])
axs[0].set_ylim([-0.1, 1.9])
axs[0].grid(True, linestyle=':', alpha=0.6)
axs[0].legend(loc='upper right', framealpha=0.9)

# Zoom window: 1.0 us to 2.0 us (5 complete conversion cycles)
mask = (t >= 1.0) & (t <= 2.0)
tz = t[mask]
vin_z = vin[mask]
vdac_z = vdac[mask]
eoc_z = eoc[mask]
b3_z = b3[mask]
b2_z = b2[mask]
b1_z = b1[mask]
b0_z = b0[mask]

# Plot 2: Zoomed V_in and V_dac
axs[1].plot(tz, vin_z, label='V_in', color='#1f77b4', linewidth=1.8)
axs[1].plot(tz, vdac_z, label='V_dac', color='#ff7f0e', linewidth=1.2)
axs[1].axhline(0.9, color='gray', linestyle='--', label='V_ref (0.9V)')
axs[1].set_ylabel('Voltage (V)')
axs[1].set_title('Zoomed View: Successive Approximation Steps (1.0 µs – 2.0 µs)', fontsize=11, fontweight='bold')
axs[1].set_xlim([1.0, 2.0])
axs[1].set_ylim([-0.1, 1.9])
axs[1].grid(True, linestyle=':', alpha=0.6)
axs[1].legend(loc='upper right', framealpha=0.9)

# Plot 3: Zoomed Digital Bit Signals
axs[2].plot(tz, b3_z > 0.9, label='B3 (MSB)', color='#2ca02c', linewidth=1.5)
axs[2].plot(tz, (b2_z > 0.9) + 1.4, label='B2', color='#9467bd', linewidth=1.5)
axs[2].plot(tz, (b1_z > 0.9) + 2.8, label='B1', color='#8c564b', linewidth=1.5)
axs[2].plot(tz, (b0_z > 0.9) + 4.2, label='B0 (LSB)', color='#e377c2', linewidth=1.5)
axs[2].set_ylabel('Digital Bits')
axs[2].set_yticks([0.5, 1.9, 3.3, 4.7])
axs[2].set_yticklabels(['B3 (MSB)', 'B2', 'B1', 'B0 (LSB)'])
axs[2].set_title('Digital Bit Progression During SAR Trials', fontsize=11, fontweight='bold')
axs[2].set_xlim([1.0, 2.0])
axs[2].set_ylim([-0.3, 5.8])
axs[2].grid(True, linestyle=':', alpha=0.6)
axs[2].legend(loc='upper right', framealpha=0.9)

# Plot 4: EOC pulses
axs[3].plot(tz, eoc_z, label='EOC (Conversion Done)', color='#d62728', linewidth=1.2)
axs[3].set_ylabel('EOC (V)')
axs[3].set_xlabel('Time (µs)')
axs[3].set_xlim([1.0, 2.0])
axs[3].set_ylim([-0.2, 2.0])
axs[3].grid(True, linestyle=':', alpha=0.6)
axs[3].legend(loc='upper right', framealpha=0.9)

plt.tight_layout()
plt.savefig('/headless/ANN/testADC/myStuff/tb_sar_adc_4bit_flat_waveform.png', dpi=200)
print('Successfully saved /headless/ANN/testADC/myStuff/tb_sar_adc_4bit_flat_waveform.png')
