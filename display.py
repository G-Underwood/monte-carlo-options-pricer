import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from simulation import prices_of_simulations, rng, execution_time
from main import ticks, simulations, initial_market_price, strike_price, risk_free_rate
from calculations import mean_trajectory, standard_deviation_trajectory
from european_call_options_pricer import average_payoff

figure, axes = plt.subplots(2, 1, figsize=(10,6), dpi=150)
# axes[0] is our graph of the stock(s) simulations (could switch to mean)
# axes[1] is a histogram of the final price of all simulations

# templates
line_style = dict(    marker=".",
                      markersize=10,
                      markerfacecolor="Black",
                      markeredgecolor="Black",
                      linestyle="solid",
                      linewidth=2)
text_style = dict(    family="Arial",
                      fontweight="bold",
                      color="Black")

# plotting
axes[1].hist(prices_of_simulations[-1], bins=50, color='lightgreen', edgecolor='black')
for i in rng.integers(low=1, high=simulations, size=100):
    axes[0].plot(range(1, ticks+1), prices_of_simulations[:,i], color='lightgray', linewidth=0.5)

axes[0].plot(range(1, ticks+1), mean_trajectory, color='blue', linewidth=1, label="\u03bc")
axes[0].plot(range(1, ticks+1), mean_trajectory + standard_deviation_trajectory, color='green',linestyle='dashed', linewidth=1, label="\u03bc + \u03c3")
axes[0].plot(range(1, ticks+1), mean_trajectory - standard_deviation_trajectory, color='red',linestyle='dashed', linewidth=1, label="\u03bc - \u03c3")

for i in np.array([0, 1]):
    axes[i].grid(axis='y', alpha=0.25, color='lightgray')
    axes[i].set_axisbelow(True)
    axes[i].spines['top'].set_visible(False)
    axes[i].spines['right'].set_visible(False)

axes[0].set_xlabel("Trading Days", **text_style, fontsize=10)
axes[0].set_ylabel("Price ($)", **text_style, fontsize=10)
axes[1].set_xlabel("Final Price ($)", **text_style, fontsize=10)
axes[1].set_ylabel("Frequency", **text_style, fontsize=10)

axes[0].set_title("Graph view of Random 100 Simulations over Time", **text_style, fontsize=20)
axes[1].set_title("Histogram of Final Price", **text_style, fontsize=20)

axes[0].legend()
plt.tight_layout()
plt.show()

# display of data

print("Monte Carlo Options Pricer\n")
final_data = {
    "Option Type": "European Call",
    "Stock Price": f"${initial_market_price:.2f}",
    "Strike Price": f"${strike_price:.2f}",
    "Volatility": 0.16,
    "Risk-Free Rate": risk_free_rate,
    "Expiry": f"{ticks/252:.2f}yr(s)",
    "":"",
    "Simulations": simulations,
    " ":" ",
    "Average Payoff": f"${average_payoff:.2f}",
    "Estimated Profit": f"${(average_payoff * (1-risk_free_rate)):.2f}"
}

series = pd.Series(data=final_data)
print(series)
