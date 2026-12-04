import sympy as sp

from .symbolic import *

def analyze_function(
    expression: sp.Expr, variable: sp.Symbol) -> dict[str, object]:
    """Собирает результаты исследования функции."""
    return {
        'domain': real_domain(expression, variable),
        'x_intercepts': x_intercepts(expression, variable),
        'y_intercept': y_intercept(expression, variable),
        'parity': function_parity(expression, variable),
        'limits_at_infinity': limits_at_infinity(expression, variable),
        'horizontal_asymptotes': horizontal_asymptotes(expression, variable),
        'vertical_asymptotes': vertical_asymptotes(expression, variable),
        'oblique_asymptotes': oblique_asymptotes(expression, variable),
        'first_derivative_signs': derivative_sign_intervals(expression, variable),
        'second_derivative_signs': derivative_sign_intervals(expression, variable, order=2),
        'local_extrema': local_extrema(expression, variable),
        'inflection_points': inflection_points(expression, variable),
    }

x = sp.Symbol('x', real=True)
result = analyze_function(x**2 - 4, x)

for key, value in result.items():
    print(key, value)