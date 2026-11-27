import pandas as pd
import matplotlib.pyplot as plt

# Data Setup
data = {
    'Price': [5.00, 6.00, 7.00, 8.00, 9.00],
    'Qd_Original': [26, 24, 22, 21, 20],
    'Qs_Original': [16, 18, 20, 21, 22]
}
df = pd.DataFrame(data)

# Calculating Shifts
df['Qd_New'] = df['Qd_Original'] - 6
df['Qs_New'] = df['Qs_Original'] * 1.10

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(df['Qd_Original'], df['Price'], label='Original Demand', color='red', marker='o')
plt.plot(df['Qs_Original'], df['Price'], label='Original Supply', color='blue', marker='o')
plt.plot(df['Qd_New'], df['Price'], label='New Demand (-6)', color='darkred', linestyle='--')
plt.plot(df['Qs_New'], df['Price'], label='New Supply (+10%)', color='darkblue', linestyle='--')

plt.title('Movie Ticket Market Analysis')
plt.xlabel('Quantity of Tickets')
plt.ylabel('Price ($)')
plt.legend()
plt.grid(True)
plt.savefig('movie_ticket_market_analysis.png')