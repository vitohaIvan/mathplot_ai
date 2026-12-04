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
        ax.plot(x_values, y_values, color='tab:blue', label='График функции')

    if analysis is not None:
        for value in analysis['vertical_asymptotes']:
            ax.axvline(float(value), color='gray', linestyle='--',label='Вертикальная асимптота')

        for value in analysis['horizontal_asymptotes']:
            ax.axhline(float(value), color='gray', linestyle='--', label='Горизонтальная асимптота')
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
                label='Наклонная асимптота'
            )
        roots = analysis['x_intercepts']
        if isinstance(roots, sp.FiniteSet):
            for root in roots:
                x_coord = float(root)
                if x_min <= x_coord <= x_max:
                    ax.scatter(x_coord, 0, color='black', zorder=3, label='Корень')

        maxima, minima = analysis['local_extrema']
        for point_x, point_y in maxima | minima:
            x_coord = float(point_x)
            if x_min <= x_coord <= x_max:
                ax.scatter(x_coord, float(point_y), color='red', zorder=3, label='Локальный экстремум')

        for point_x, point_y in analysis['inflection_points']:
            x_coord = float(point_x)
            if x_min <= x_coord <= x_max:
                ax.scatter(
                    x_coord, float(point_y),
                    color='purple', marker='D', zorder=3, label='Точка перегиба'
                )

        y_intercept = analysis['y_intercept']
        if y_intercept is not None and x_min <= 0 <= x_max:
            _, point_y = y_intercept
            ax.scatter(0, float(point_y), color='blue', zorder=3, label='Пересечение с Oy')

        handles, labels = ax.get_legend_handles_labels()
        if labels:
            unique_entries = dict(zip(labels, handles))
            ax.legend(
                unique_entries.values(),
                unique_entries.keys(),
                loc='upper left',
                bbox_to_anchor=(1.02, 1),
                borderaxespad=0,
            )
    fig.tight_layout()
    ax.grid(True)
    return fig
