import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from .symbolic import *

def plot_function(expression: sp.Expr, variable: sp.Symbol,
                x_min: float = -5, x_max: float = 5, *,
                analysis: dict[str, object] | None = None,):
    """Построения графика"""
    calculate = sp.lambdify(variable, expression, modules='numpy')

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
        y_values = np.broadcast_to(calculate(x_values), x_values.shape)
        ax.plot(x_values, y_values)

    if analysis is not None:
        for value in analysis['vertical_asymptotes']:
            ax.axvline(float(value), color='gray', linestyle='--')

        for value in analysis['horizontal_asymptotes']:
            ax.axhline(float(value), color='gray', linestyle='--')
        for k, b in analysis['oblique_asymptotes']:
            slope = float(k)
            intercept = float(b)

            y_left = slope * x_min + intercept
            y_right = slope * x_max + intercept

            ax.plot(
                [x_min, x_max],
                [y_left, y_right],
                color='gray',
                linestyle='--',
            )
    ax.grid(True)
    return fig
