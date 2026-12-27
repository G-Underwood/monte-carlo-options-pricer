from statistics import NormalDist
import numpy as np

N = NormalDist().cdf



def call_price(S_0, K, r, sigma, T):
    """
    calculates the expectation for a European call price
    :param S_0: initial market price
    :param K: strike price
    :param r: risk-free rate
    :param sigma: volatility
    :param T: time
    :return: the expected call price
    """
    d_1 = (np.log(S_0/K) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))
    d_2 = d_1 - sigma * np.sqrt(T)

    return S_0 * N(d_1) - K * np.exp(- r * T) * N(d_2)


if "__main__" == __name__:
    print(call_price(100, 110, 0.05, 0.16, 1))