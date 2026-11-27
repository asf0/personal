import matplotlib.pyplot as plt
import numpy as np

# 1. Define the Market Data
q = np.linspace(0, 100, 200)  # Quantity range

# Demand Curve (Stays constant)
# Price = 10 - 0.1 * Quantity
demand = 10 - 0.1 * q

# Initial Supply Curve (Before Externalities)
# Price = 1 + 0.1 * Quantity
supply_initial = 1 + 0.1 * q

# 2. Define Shifts based on Externalities

# Scenario A: Negative Externality (Tax imposed)
# Tax increases cost, shifting Supply UP/LEFT
tax_amount = 2.0
supply_taxed = supply_initial + tax_amount

# Scenario B: Positive Externality (Subsidy given)
# Subsidy decreases cost, shifting Supply DOWN/RIGHT
subsidy_amount = 2.0
supply_subsidized = supply_initial - subsidy_amount

# 3. Create the Plots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# --- Graph 1: Negative Externality (Tax) ---
ax1.plot(q, demand, label='Demand', color='blue', linewidth=2)
ax1.plot(q, supply_initial, label='Original Supply (S0)', color='gray', linestyle='--')
ax1.plot(q, supply_taxed, label='Supply with Tax (S1)', color='red', linewidth=2)

# Calculate Equilibrium Points
# Original: 10 - 0.1q = 1 + 0.1q  => 9 = 0.2q => q=45, p=5.5
e0_q = 45
e0_p = 5.5
# Taxed: 10 - 0.1q = (1+2) + 0.1q => 7 = 0.2q => q=35, p=6.5
e1_q = 35
e1_p = 6.5

# Annotations
ax1.set_title("Negative Externality: Impact of a Tax\n(Supply Shifts Left)", fontsize=14)
ax1.set_xlabel("Quantity of Donuts", fontsize=12)
ax1.set_ylabel("Price ($)", fontsize=12)
ax1.legend()
ax1.grid(True, alpha=0.3)

# Draw arrows/points for equilibrium shift
ax1.scatter([e0_q], [e0_p], color='black', zorder=5)
ax1.text(e0_q+2, e0_p, f'Original Price\n${e0_p}0', verticalalignment='center')
ax1.scatter([e1_q], [e1_p], color='red', zorder=5)
ax1.text(e1_q+2, e1_p+0.5, f'New Price\n${e1_p}0', color='red', fontdict={'weight': 'bold'})

# Arrow indicating shift
ax1.annotate('', xy=(20, 5), xytext=(20, 3),
            arrowprops=dict(facecolor='red', shrink=0.05, alpha=0.5))
ax1.text(22, 4, "Tax Increases Cost", color='red')


# --- Graph 2: Positive Externality (Subsidy) ---
ax2.plot(q, demand, label='Demand', color='blue', linewidth=2)
ax2.plot(q, supply_initial, label='Original Supply (S0)', color='gray', linestyle='--')
ax2.plot(q, supply_subsidized, label='Supply with Subsidy (S1)', color='green', linewidth=2)

# Calculate Equilibrium Points
# Subsidized: 10 - 0.1q = (1-2) + 0.1q => 11 = 0.2q => q=55, p=4.5
e2_q = 55
e2_p = 4.5

# Annotations
ax2.set_title("Positive Externality: Impact of a Subsidy\n(Supply Shifts Right)", fontsize=14)
ax2.set_xlabel("Quantity of Donuts", fontsize=12)
ax2.set_ylabel("Price ($)", fontsize=12)
ax2.legend()
ax2.grid(True, alpha=0.3)

# Draw arrows/points for equilibrium shift
ax2.scatter([e0_q], [e0_p], color='black', zorder=5)
ax2.text(e0_q-15, e0_p, f'Original Price\n${e0_p}0', verticalalignment='center')
ax2.scatter([e2_q], [e2_p], color='green', zorder=5)
ax2.text(e2_q+2, e2_p, f'New Price\n${e2_p}0', color='green', fontdict={'weight': 'bold'})

# Arrow indicating shift
ax2.annotate('', xy=(20, 1), xytext=(20, 3),
            arrowprops=dict(facecolor='green', shrink=0.05, alpha=0.5))
ax2.text(22, 2, "Subsidy Lowers Cost", color='green')

plt.tight_layout()
plt.show()