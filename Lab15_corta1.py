"""
Author: Christopher Orta
Date: 12/1/2025
Purpose: The purpose of this program is to take my favorite math formula and plot it using matplotlib
"""
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# Creates range of years, home price, and income
years = list(range(2025, 2075))
home_prices = [200000 + (y - 2025) ** 3 * 1000 for y in years]
income = [40000 + (y - 2025) * 800 for y in years]

plt.figure(figsize=(10, 6))

# Plots
plt.plot(years, home_prices, label="Home Price", linewidth=2)
plt.plot(years, income, label="Income", linewidth=5)

# Adds a legend
plt.legend()

# Labels for x,y and title
plt.xlabel("Year")
plt.ylabel("Dollars ($)")
plt.title("Home Prices vs Income Over Time")

# Format y axis for USD
def dollar_format(x, pos):
    return f'${x:,.0f}'

plt.gca().yaxis.set_major_formatter(FuncFormatter(dollar_format))

# Logic to show plot
plt.grid(True)
plt.ylim(200000, None)
plt.show()

