from settings import randomised_stock_data_series as df_1, ticks
import numpy as np

# discounting (accounting for inflation)
initial_value = float(df_1["Initial Market Price"])
r = float(df_1["Drift"])

time = ticks/252 # in years
initial_to_final_ratio = np.exp(- r * time)

def discounting(value):
    """
    accounts the value for inflation (only final value can be used here)
    :param value:
    :return:
    """
    return value * initial_to_final_ratio

