import sympy as sp
from sympy.calculus.util import continuous_domain


def evaluate(expression: sp.Expr, variable: sp.Symbol, 
             value : int | float | sp.Expr) -> sp.Expr:
    """Подставляет значение переменной в выражение."""
    return expression.subs(variable, value)

def expand_expression(expression: sp.Expr) -> sp.Expr:
    """Раскрывает скобки в выражении"""
    return expression.expand()

def y_intercept(expression: sp.Expr, variable: sp.Symbol) -> tuple[int, sp.Expr] | None:
    """Возвращает точку пересечения с осью Oy, если она есть."""
    y = evaluate(expression, variable, 0)
    if y.is_real and y.is_finite:
        return (0,y)
    return None

def real_domain(expression: sp.Expr, variable: sp.Symbol) -> sp.Set:
    """Возвращает действительную область определения выражения."""
    return continuous_domain(expression, variable, sp.S.Reals)

def x_intercepts(expression: sp.Expr, variable: sp.Symbol) -> sp.Set:
    """Возвращает значения x, при которых график пересекает или касается Ox."""
    domain = real_domain(expression, variable)
    return sp.solveset(expression, variable, domain)

def function_parity(expression: sp.Expr, variable: sp.Symbol) -> str:
    """Определяет четность функции"""
    reflected = evaluate(expression, variable, -variable)

    original_domain = real_domain(expression, variable)
    reflected_domain = real_domain(reflected, variable)

    if original_domain != reflected_domain:
        return 'neither'

    is_even = sp.simplify(reflected-expression) == 0
    is_odd = sp.simplify(reflected+expression) == 0

    if is_even and is_odd: 
        return 'both'
    if is_even:
        return 'even'
    if is_odd:
        return 'odd'
    return 'neither'
