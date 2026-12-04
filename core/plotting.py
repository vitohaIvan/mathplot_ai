import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from .symbolic import *

def plot_function(expression: sp.Expr, variable: sp.Symbol,
                  x_min: float = -5, x_max: float = 5):
    """Построения графика"""
    calculate = sp.lambdify(variable, expression, modules='numpy')
    x_values = np.linspace(x_min, x_max, 501)
    y_values = calculate(x_values)

    fig, ax = plt.subplots()
    visible_domain = real_domain(expression, variable).intersect(sp.Interval(x_min, x_max))

    intervals = (
        visible_domain.args if isinstance(visible_domain, sp.Union) else (visible_domain,))
    for intr in intervals:
        if not isinstance(intr, sp.Interval):
            continue
        x_values = np.linspace(float(intr.start), float(intr.end), 501)
        if intr.left_open:
            x_values = x_values[1:]
        if intr.right_open:
            x_values = x_values[:-1]
        ax.plot(x_values, calculate(x_values))
    ax.grid(True)
    return fig
