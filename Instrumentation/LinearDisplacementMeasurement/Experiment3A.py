import numpy as np
import matplotlib.pyplot as plt

# 1. Data from the table
resistance = np.array([1.018, 2.020, 3.360, 4.620, 5.880, 7.137, 8.337, 9.680, 11.521, 11.910])
moving_coil = np.array([0.0, 0.6, 1.4, 2.4, 3.6, 5.0, 6.2, 7.6, 9.8, 10.8])
digital_multimeter = np.array([0.000, 0.731, 2.290, 3.742, 5.250, 6.867, 8.096, 9.537, 11.302, 12.100])

# 2. Calculate linear regression (best-fit line) and correlation
# Moving Coil Meter
m_mc, c_mc = np.polyfit(resistance, moving_coil, 1)
r_mc = np.corrcoef(resistance, moving_coil)[0, 1]
r2_mc = r_mc ** 2

# Digital Multimeter
m_dm, c_dm = np.polyfit(resistance, digital_multimeter, 1)
r_dm = np.corrcoef(resistance, digital_multimeter)[0, 1]
r2_dm = r_dm ** 2

# Generate x-values for smooth straight lines
x_line = np.linspace(resistance.min(), resistance.max(), 100)
y_line_mc = m_mc * x_line + c_mc
y_line_dm = m_dm * x_line + c_dm

# 3. Create the plot
plt.figure(figsize=(10, 6))

# Plot Moving Coil Meter (Blue)
plt.scatter(resistance, moving_coil, color='blue', marker='o', s=50)
plt.plot(
    x_line, y_line_mc, color='blue', linestyle='-', linewidth=2,
    label=f'Moving Coil Meter (Blue)\n  $y = {m_mc:.4f}x {c_mc:+.4f}$\n  $r = {r_mc:.4f}$, $R^2 = {r2_mc:.4f}$'
)

# Plot Digital Multimeter (Red)
plt.scatter(resistance, digital_multimeter, color='red', marker='s', s=50)
plt.plot(
    x_line, y_line_dm, color='red', linestyle='-', linewidth=2,
    label=f'Digital Multimeter (Red)\n  $y = {m_dm:.4f}x {c_dm:+.4f}$\n  $r = {r_dm:.4f}$, $R^2 = {r2_dm:.4f}$'
)

# 4. Formatting and labels
plt.title('Voltage vs. Resistance ($R_2$) - 10k Resistor - DVM and MC only', fontsize=14, fontweight='bold')
plt.xlabel('Resistance, $R_2$ (k$\Omega$)', fontsize=12)
plt.ylabel('Voltage (V)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper left', fontsize=10, frameon=True, shadow=True)

plt.tight_layout()
plt.show()
