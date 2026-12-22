import numpy as np
import pandas as pd
from simulation import prices_of_simulations
from main import ticks

# mean trajectory
mean_trajectory = np.empty(ticks)
for i in range(1, ticks):
    mean_trajectory[i] = np.mean(prices_of_simulations[i])

# standard deviation trajectory
standard_deviation_trajectory = np.empty(ticks)
for i in range(1, ticks):
    standard_deviation_trajectory[i] = np.std(prices_of_simulations[i])
standard_deviation_trajectory[0] = 0
