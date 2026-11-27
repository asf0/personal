import matplotlib.pyplot as plt
import numpy as np

# Set up the figure
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Data
q = np.linspace(10, 30, 100)
d_wage = 24 - 0.6 * q 
s_wage = 0.6 * q 

# --- Diagram 1: Equilibrium ---
ax1.plot(q, d_wage, label='Labor Demand', color='blue')
ax1.plot(q, s_wage, label='Labor Supply', color='orange')
ax1.scatter([20], [12], color='black', zorder=5)
ax1.set_title("Before: Equilibrium at $12")
ax1.legend()

# --- Diagram 2: Price Floor ---
ax2.plot(q, d_wage, label='Labor Demand', color='blue')
ax2.plot(q, s_wage, label='Labor Supply', color='orange')

# The Price Floor (Minimum Wage)
price_floor = 15
ax2.axhline(y=price_floor, color='red', linestyle='--', label='Min Wage $15')

# Mark the Surplus
ax2.scatter([15, 25], [15, 15], color='red', zorder=5)
ax2.set_title("After: Price Floor at $15")
ax2.legend()

plt.tight_layout()
plt.savefig('mcdonalds_economics_graphs.png')
print("Done! Refresh your VS Code file explorer to see the image.")