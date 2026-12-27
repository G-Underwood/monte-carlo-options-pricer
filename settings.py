import pandas as pd

# customisable data
seed=1
strike_price = 110
ticks = 252
trading_days = 252
expiry = ticks / trading_days

simulations = 10_000

# randomised stock data
initial_market_price = 100
risk_free_rate = 0.05
volatility = 0.16
drift = 0.05
risk_neutral_measure = 0.0

randomised_stock_data = {
    "Initial Market Price": initial_market_price,
    "Risk Free Rate": risk_free_rate,
    "Volatility": volatility,
    "Drift": drift,
    "Risk Neutral Measure": risk_neutral_measure
}

randomised_stock_data_series = pd.Series(data=randomised_stock_data)
