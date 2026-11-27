import matplotlib.pyplot as plt
import numpy as np

# Define Quantity range (in millions of metric tons)
q = np.linspace(0, 4, 100)

# 1. Define US Domestic Supply Curve
# Slope calculated from points (1.0, 600) and (2.5, 900)
# P = 200Q + 400
supply_us = 200 * q + 400

# 2. Define US Domestic Demand Curve
# Slope calculated from points (3.0, 600) and (2.5, 900)
# P = -600Q + 2400
demand_us = -600 * q + 2400

# 3. Create the Plot
plt.figure(figsize=(10, 7))

# Plot Curves
plt.plot(q, supply_us, label='US Domestic Supply', color='green', linewidth=3)
plt.plot(q, demand_us, label='US Domestic Demand', color='blue', linewidth=3)

# Add Reference Lines for Prices
plt.axhline(600, color='gray', linestyle=':', linewidth=2, label='World Price ($600)')
plt.axhline(900, color='orange', linestyle='--', linewidth=2, label='New Tariff Price ($900)')

# Highlight Key Points
plt.scatter([1.0], [600], color='black', s=100, zorder=5) # Before Tariff Supply
plt.text(1.1, 580, 'Before Tariff Supply\n(1M tons)', fontsize=10, verticalalignment='top')

plt.scatter([2.5], [900], color='black', s=150, zorder=5) # New Equilibrium
plt.text(2.6, 910, 'New Equilibrium\n(2.5M tons, $900)', fontsize=10)

# Formatting
plt.title('US Steel Market: Impact of Tariff')
plt.xlabel('Quantity (Millions of Metric Tons)')
plt.ylabel('Price per Metric Ton ($)')
plt.xlim(0, 4)
plt.ylim(400, 1200)
plt.legend(loc='upper right')
plt.grid(True, alpha=0.3)

# Show/Save
plt.savefig('steel_tariff_python_graph.png')
plt.show()