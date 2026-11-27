import matplotlib.pyplot as plt

# --- Data Preparation ---
# Quantities (0 to 5 for Total Cost/Revenue)
quantities_tr_tc = [0, 1, 2, 3, 4, 5]
# Quantities (1 to 5 for Marginal Cost)
quantities_mc = [1, 2, 3, 4, 5]

# Financial Data
fixed_cost = 100
variable_costs = [0, 64, 84, 114, 184, 270]
total_costs = [fixed_cost + vc for vc in variable_costs]
price = 72
total_revenue = [price * q for q in quantities_tr_tc]

# Marginal Cost Calculation
marginal_costs = []
for i in range(1, len(total_costs)):
    mc = total_costs[i] - total_costs[i-1]
    marginal_costs.append(mc)

# --- Plot 1: Question 7 (Total Revenue and Total Cost) ---
plt.figure(figsize=(10, 6))
plt.plot(quantities_tr_tc, total_revenue, label='Total Revenue (TR)', color='green', marker='o', linestyle='--')
plt.plot(quantities_tr_tc, total_costs, label='Total Cost (TC)', color='red', marker='o', linestyle='-')

plt.title('Total Revenue and Total Cost Curves', fontsize=14)
plt.xlabel('Quantity (Units)', fontsize=12)
plt.ylabel('Dollars ($)', fontsize=12)
plt.legend()
plt.grid(True)
plt.xticks(quantities_tr_tc)

# Save the first graph
plt.savefig('question_7_graph.png', dpi=300)
print("Saved 'question_7_graph.png'")
plt.close() # Close the plot to free up memory

# --- Plot 2: Question 8 (Marginal Cost Curve) ---
plt.figure(figsize=(10, 6))
plt.plot(quantities_mc, marginal_costs, label='Marginal Cost (MC)', color='blue', marker='s', linestyle='-', linewidth=2)

plt.title('Marginal Cost Curve', fontsize=14)
plt.xlabel('Quantity (Units)', fontsize=12)
plt.ylabel('Dollars ($)', fontsize=12)
plt.legend()
plt.grid(True)
plt.xticks(quantities_mc)
plt.ylim(0, max(marginal_costs) + 10)

# Save the second graph
plt.savefig('question_8_graph.png', dpi=300)
print("Saved 'question_8_graph.png'")
plt.close()