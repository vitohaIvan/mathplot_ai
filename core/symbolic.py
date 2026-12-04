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

def limits_at_infinity(expression: sp.Expr, variable: sp.Symbol) -> tuple[sp.Expr, sp.Expr]:
    """Возвращает пределы при x → −∞ и x → +∞."""
    pos_inf = sp.limit(expression, variable, sp.oo)
    neg_inf = sp.limit(expression, variable, -sp.oo)
    return (neg_inf, pos_inf)

def horizontal_asymptotes(expression: sp.Expr, variable: sp.Symbol) -> set[sp.Expr]:
    """Возвращает высоты горизонтальных асимптот."""
    limits = limits_at_infinity(expression, variable)
    heights = set()

    for lim in limits:
        if lim.is_number and lim.is_real and lim.is_finite:
            heights.add(lim)
    return heights

def vertical_asymptotes(expression: sp.Expr, variable: sp.Symbol) -> set[sp.Expr]:
    """Возвращает координаты вертикальных ассимптот"""
    domain = real_domain(expression, variable)
    asymptotes = set()

    if isinstance(domain, sp.Union):
        intervals = domain.args
    else:
        intervals = (domain,)
    
    for intr in intervals:
        if not isinstance(intr, sp.Interval):
            continue
        boundaries = ((intr.start, '+'), (intr.end, '-'))

        for point, direction in boundaries:
            if not point.is_finite:
                continue

            limit = sp.limit(expression, variable, point, dir=direction)
            if limit in (sp.oo, -sp.oo):
                asymptotes.add(point)
    return asymptotes

def oblique_asymptotes( expression: sp.Expr, variable: sp.Symbol) -> set[tuple[sp.Expr, sp.Expr]]:
    """Возвращает пары (k, b) для наклонных асимптот."""
    asymptotes = set()

    for inf in (-sp.oo, sp.oo):
        k = sp.limit(expression / variable, variable, inf)

        if not (k.is_number and k.is_real and k.is_finite and k != 0):
            continue
        b = sp.limit(expression - k * variable, variable, inf)
        if b.is_number and b.is_real and b.is_finite:
            asymptotes.add((k, b))
    return asymptotes

def stationary_points(expression: sp.Expr, variable: sp.Symbol) -> sp.Set:
    """Возвращает значения x, в которых производная равна нулю."""
    derivative = sp.diff(expression, variable)
    domain = real_domain(expression, variable)
    return sp.solveset(derivative, variable, domain)

def derivative_sign_intervals(expression: sp.Expr, variable: sp.Symbol, order: int = 1) -> tuple[sp.Set, sp.Set]:
    """Возвращает множества, где производная положительна и отрицательна."""
    derivative = sp.diff(expression, variable, order)
    domain = real_domain(expression, variable)

    pos = sp.solve_univariate_inequality(
        derivative > 0, variable, relational=False, domain=domain)
    neg = sp.solve_univariate_inequality(
        derivative < 0, variable, relational= False, domain=domain)
    return (pos,neg)

def _interval_bounds(points: sp.Set) -> tuple[set[sp.Expr], set[sp.Expr]]:
    """Собирает начала и концы интервалов."""
    parts = points.args if isinstance(points, sp.Union) else (points,)
    starts = set()
    ends = set()

    for part in parts:
        if isinstance(part, sp.Interval):
            starts.add(part.start)
            ends.add(part.end)

    return starts, ends

def local_extrema(expression: sp.Expr, variable: sp.Symbol
        ) -> tuple[set[tuple[sp.Expr, sp.Expr]], set[tuple[sp.Expr, sp.Expr]]]:
    """Возвращает пару множеств: точки максимумов и минимумов."""
    maxima = set()
    minima = set()
    if not expression.has(variable):
        return maxima, minima
    points = stationary_points(expression, variable)

    if points == sp.S.EmptySet:
        return maxima, minima

    if not isinstance(points, sp.FiniteSet):
        raise NotImplementedError('Ожидается конечное множество стационарных точек')

    pos, neg = derivative_sign_intervals(expression, variable)
    pos_starts, pos_ends = _interval_bounds(pos)
    neg_starts, neg_ends = _interval_bounds(neg)

    for x in points:
        if x in pos_ends and x in neg_starts:
            maxima.add((x, evaluate(expression, variable, x)))
        elif x in neg_ends and x in pos_starts:
            minima.add((x, evaluate(expression, variable, x)))

    return maxima, minima 

def inflection_points(expression: sp.Expr, variable: sp.Symbol) -> set[tuple[sp.Expr, sp.Expr]]:
    """Возвращает точки перегиба в виде пар (x, y)."""
    pos, neg = derivative_sign_intervals(expression, variable, order=2)
    pos_starts, pos_ends = _interval_bounds(pos)
    neg_starts, neg_ends = _interval_bounds(neg)

    candidates = (pos_ends & neg_starts) | (neg_ends & pos_starts)
    domain = real_domain(expression, variable)
    points = set()
    for x in candidates:
        if x in domain:
            y = evaluate(expression, variable, x)
            points.add((x, y))
    return points