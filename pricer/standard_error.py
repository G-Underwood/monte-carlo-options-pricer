import numpy as np
from settings import simulations
from pricer.payoffs import df

price = df["Payoff"].mean()
standard_deviation = df["Payoff"].std()

def ninty_five_percent_confidence_interval():
    """
    finds the standard error of the mean trajectory and standard deviation trajectory
    :return: 95% confidence interval
    """
    s = standard_deviation
    N = simulations
    standard_error = s / np.sqrt(N)
    return 1.96 * standard_error

def standard_error():
    """
     finds the standard error of the mean trajectory and standard deviation trajectory
     :return: standard error
     """
    s = standard_deviation
    N = simulations
    return s / np.sqrt(N)

print(f"standard error: {standard_error():.2f}")
print(f"${price:.2f} +/- {ninty_five_percent_confidence_interval():.2f}")