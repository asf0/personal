import pandas as pd
import matplotlib.pyplot as plt

# 1. Organize data into a DataFrame
data = {
    'Price': [3.00, 3.20, 3.40, 3.60, 3.80, 4.00],
    'Qd_Original': [750, 700, 650, 620, 600, 590],
    'Qs_Original': [540, 600, 650, 700, 720, 730]
}
df = pd.DataFrame(data)

# 2. Use vector operations to calculate shifts (much faster than loops)
# Situation A: Supply decreases by 80 units
df['Qs_Shifted'] = df['Qs_Original'] - 80

# Situation B: Demand increases by 20%
df['Qd_Shifted'] = df['Qd_Original'] * 1.20

# 3. Plotting
plt.figure(figsize=(10, 7))

# Plotting the original lines
plt.plot(df['Qd_Original'], df['Price'], label='Original Demand ($D_1$)', color='red', marker='o')
plt.plot(df['Qs_Original'], df['Price'], label='Original Supply ($S_1$)', color='blue', marker='o')

# Plotting the shifted lines
plt.plot(df['Qs_Shifted'], df['Price'], label='New Supply ($S_2$: -80 units)', color='darkblue', linestyle='--', marker='s')
plt.plot(df['Qd_Shifted'], df['Price'], label='New Demand ($D_2$: +20%)', color='darkred', linestyle='--', marker='s')

# 4. Styling the graph
plt.title('Market for Cheddar Cheese Analysis', fontsize=15)
plt.xlabel('Quantity (lbs)', fontsize=12)
plt.ylabel('Price per Pound ($)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

# Mark the Equilibrium Points
# Initial Equilibrium
plt.scatter(650, 3.40, color='black', zorder=5) 
plt.annotate('$E_1$ ($3.40, 650)', (650, 3.40), textcoords="offset points", xytext=(10,5), ha='center')

# Supply Shift Equilibrium
plt.scatter(620, 3.60, color='black', zorder=5) 
plt.annotate('$E_2$ ($3.60, 620)', (620, 3.60), textcoords="offset points", xytext=(-30,5), ha='center')

# Demand Shift Equilibrium
plt.scatter(720, 3.80, color='black', zorder=5) 
plt.annotate('$E_3$ ($3.80, 720)', (720, 3.80), textcoords="offset points", xytext=(20,10), ha='center')

plt.tight_layout()
plt.savefig('market_cheddar_cheese_analysis.png')