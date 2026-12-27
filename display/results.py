import pandas as pd
from settings import simulations, initial_market_price, strike_price, risk_free_rate, volatility, expiry
from pricer.payoffs import average_payoff
from pricer.discounting import discounting

def show_results():
    print("Monte Carlo Options Pricer\n")
    final_data = {
        "Option Type": "European Call",
        "Stock Price": f"${initial_market_price:.2f}",
        "Strike Price": f"${strike_price:.2f}",
        "Volatility": volatility,
        "Risk-Free Rate": risk_free_rate,
        "Expiry": f"{expiry:.2f}yr(s)",
        "":"",
        "Simulations": simulations,
        " ":" ",
        "Average Payoff": f"${average_payoff:.2f}",
        "Option Price": f"${(discounting(average_payoff)):.2f}"
    }

    series = pd.Series(data=final_data)
    print(series)
