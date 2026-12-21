import numpy as np
import matplotlib.pyplot as plt

# 1. Data from the table
resistance = np.array([1.10, 12.33, 23.40, 34.92, 48.53, 60.22, 71.79, 83.22, 97.80, 101.18])
moving_coil = np.array([0.1, 0.8, 1.0, 1.3, 1.6, 2.0, 2.8, 4.0, 7.2, 11.1])
digital_multimeter = np.array([0.01, 1.27, 2.94, 4.26, 5.62, 6.96, 8.37, 9.85, 11.57, 12.13])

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
plt.title('Voltage vs. Resistance ($R_2$) - 100k Resistor - DVM and MC only', fontsize=14, fontweight='bold')
plt.xlabel('Resistance, $R_2$ (k$\Omega$)', fontsize=12)
plt.ylabel('Voltage (V)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper left', fontsize=10, frameon=True, shadow=True)

plt.tight_layout()
plt.show()
