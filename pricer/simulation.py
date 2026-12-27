import numpy as np
import pandas as pd
import time
from settings import (
    ticks,
    initial_market_price,
    simulations,
    seed,
    risk_free_rate,
    volatility,
)

rng = np.random.default_rng(seed)
change_in_time = 1 / ticks

# geometric brownian motion
def geometric_brownian_motion(initial_price, mean=risk_free_rate, standard_deviation=volatility):
        return initial_price * np.exp((mean - standard_deviation ** 2 / 2)*change_in_time + standard_deviation * np.sqrt(change_in_time) * rng.normal(0, 1))

ran_num = rng.standard_normal((ticks, simulations))

def simulate_price_path(mean=risk_free_rate, standard_deviation=volatility):
    market_prices = np.empty(ticks)
    current_price = initial_market_price
    market_prices[0] = current_price

    for i in range(1, ticks):
        # update price
        current_price = geometric_brownian_motion(current_price, mean, standard_deviation)
        market_prices[i] = current_price

    return np.array(market_prices)

# running the simulation
prices_of_simulations = np.empty((ticks, simulations)) # 252 rows 100 columns
start_time = time.perf_counter()

for i in range(simulations):
    prices = simulate_price_path()
    prices_of_simulations[:,i] = prices


end_time = time.perf_counter()
execution_time = end_time - start_time