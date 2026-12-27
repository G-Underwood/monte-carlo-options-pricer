from pricer.simulation import prices_of_simulations
from settings import simulations, strike_price
import pandas as pd
import numpy as np

# pandas data frame of prices
payoff = list(prices_of_simulations[-1])
for i in range(simulations):
    payoff[i] -= strike_price
    if payoff[i] < 0:
        payoff[i] = 0

data = {"Simulation": list(range(1, simulations+1)),
        "Final Price": prices_of_simulations[-1],
        "Payoff": payoff
}
df = pd.DataFrame(data=data)
average_payoff = df["Payoff"].mean()
