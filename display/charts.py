import matplotlib.pyplot as plt
import numpy as np
from settings import ticks, simulations
from pricer.simulation import prices_of_simulations, rng
from pricer.trajectories import mean_trajectory, standard_deviation_trajectory

def show_charts():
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
