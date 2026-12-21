import numpy as np
import matplotlib.pyplot as plt

# 1. Data from the table (Both connecting simultaneously)
resistance = np.array([1.10, 12.33, 23.40, 34.92, 48.53, 60.22, 71.79, 83.22, 97.80, 101.18])
moving_coil_simul = np.array([0.2, 0.8, 1.0, 1.2, 1.6, 2.0, 2.8, 3.8, 7.2, 11.2])
digital_multimeter_simul = np.array([0.14, 0.66, 0.93, 1.19, 1.52, 1.82, 2.54, 3.57, 6.94, 11.01])

# 2. Calculate linear regression (best-fit line) and correlation
# Moving Coil Meter
m_mc, c_mc = np.polyfit(resistance, moving_coil_simul, 1)
r_mc = np.corrcoef(resistance, moving_coil_simul)[0, 1]
r2_mc = r_mc ** 2

# Digital Multimeter
m_dm, c_dm = np.polyfit(resistance, digital_multimeter_simul, 1)
r_dm = np.corrcoef(resistance, digital_multimeter_simul)[0, 1]
r2_dm = r_dm ** 2

# Generate x-values for smooth straight lines
x_line = np.linspace(resistance.min(), resistance.max(), 100)
y_line_mc = m_mc * x_line + c_mc
y_line_dm = m_dm * x_line + c_dm

# 3. Create the plot
plt.figure(figsize=(10, 6))

# Plot Moving Coil Meter (Blue)
plt.scatter(resistance, moving_coil_simul, color='blue', marker='o', s=50)
plt.plot(
    x_line, y_line_mc, color='blue', linestyle='-', linewidth=2,
    label=f'Moving Coil Meter (Blue)\n  $y = {m_mc:.4f}x {c_mc:+.4f}$\n  $r = {r_mc:.4f}$, $R^2 = {r2_mc:.4f}$'
)

# Plot Digital Multimeter (Red)
plt.scatter(resistance, digital_multimeter_simul, color='red', marker='s', s=50)
plt.plot(
    x_line, y_line_dm, color='red', linestyle='-', linewidth=2,
    label=f'Digital Multimeter (Red)\n  $y = {m_dm:.4f}x {c_dm:+.4f}$\n  $r = {r_dm:.4f}$, $R^2 = {r2_dm:.4f}$'
)

# 4. Formatting and labels
plt.title('Voltage vs. Resistance ($R_2$) - 100k Resistor - both DVM and MC', fontsize=13, fontweight='bold')
plt.xlabel('Resistance, $R_2$ (k$\Omega$)', fontsize=12)
plt.ylabel('Voltage (V)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper left', fontsize=10, frameon=True, shadow=True)

plt.tight_layout()
plt.show()
