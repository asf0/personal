import matplotlib.pyplot as plt
import numpy as np

# Define range for Quantity of Loans
q = np.linspace(0, 100, 200)

# Supply of Loans
supply_p = 0.05 * q + 1

# Demand 1 (Today)
demand1_p = 7 - 0.05 * q

# Demand 2 (Next Month) - Shifted Left
demand2_p = 6 - 0.05 * q

plt.figure(figsize=(10, 7))

# Plot Curves
plt.plot(q, supply_p, label='Supply', color='green', linewidth=3)
plt.plot(q, demand1_p, label='Demand Today (D1)', color='blue', linewidth=3)
plt.plot(q, demand2_p, label='Demand Next Month (D2)', color='lightblue', linewidth=3, linestyle='--')

# Plot Equilibrium Points
plt.scatter([60], [4.1], color='black', s=150, zorder=5) # Current
plt.scatter([50], [3.5], color='black', s=150, zorder=5) # Predicted

# Labels and Formatting
plt.text(62, 4.1, 'Current Rate (4.1%)', fontsize=12)
plt.text(35, 3.5, 'Predicted Rate (Lower)', fontsize=12)
plt.title('Market for Home Loans: Predicted Interest Rate Drop')
plt.xlabel('Quantity of Loans')
plt.ylabel('Interest Rate (%)')
plt.grid(True, linestyle=':', alpha=0.6)

plt.savefig('loan_market_shift.png')