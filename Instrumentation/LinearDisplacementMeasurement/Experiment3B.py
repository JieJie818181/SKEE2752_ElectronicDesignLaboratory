import numpy as np
import matplotlib.pyplot as plt

# 1. Data from the table (Both connecting simultaneously)
resistance = np.array([1.018, 2.020, 3.360, 4.620, 5.880, 7.137, 8.337, 9.680, 11.521, 11.910])
moving_coil_simul = np.array([0.0, 0.8, 1.8, 2.8, 3.8, 4.8, 6.2, 7.6, 10.0, 11.0])
digital_multimeter_simul = np.array([0.001, 0.657, 1.602, 2.671, 3.604, 4.657, 6.071, 7.331, 9.720, 10.930])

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
