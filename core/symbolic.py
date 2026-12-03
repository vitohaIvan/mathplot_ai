import sympy as sp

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

