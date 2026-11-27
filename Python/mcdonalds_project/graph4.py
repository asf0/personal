import matplotlib.pyplot as plt

# Data from your screenshots
interest_rates = [4.0, 4.5, 4.7, 8]
monthly_payments = [21655.90, 24514.63, 24916.23, 32144.49] 

# Create the plot
plt.figure(figsize=(8, 5))
plt.plot(interest_rates, monthly_payments, marker='o', linestyle='-', color='b')

# Adding labels and title
plt.title('Impact of Interest Rates on Monthly House Payment')
plt.xlabel('Interest Rate (%)')
plt.ylabel('Total Monthly Payment ($)')
plt.grid(True, linestyle='--', alpha=0.7)

# Add data labels to points
for i, txt in enumerate(monthly_payments):
    plt.annotate(f"${txt:,.2f}", (interest_rates[i], monthly_payments[i]), 
                 textcoords="offset points", xytext=(0,10), ha='center')

plt.savefig("interest_rates_vs_payments.png")