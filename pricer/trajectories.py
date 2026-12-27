import numpy as np
from pricer.simulation import prices_of_simulations
from settings import ticks, initial_market_price

# mean trajectory
mean_trajectory = np.empty(ticks)
for i in range(1, ticks):
    mean_trajectory[i] = np.mean(prices_of_simulations[i])
mean_trajectory[0] = initial_market_price

# standard deviation trajectory
standard_deviation_trajectory = np.empty(ticks)
for i in range(1, ticks):
    standard_deviation_trajectory[i] = np.std(prices_of_simulations[i])
standard_deviation_trajectory[0] = np.std(prices_of_simulations[0])

