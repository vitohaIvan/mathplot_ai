import pytest
import sympy as sp

from core.parser import parse_function


x = sp.Symbol('x', real=True)


@pytest.mark.parametrize('text, expected', [
    ('4', sp.Integer(4)),
    ('x', x),
    ('  x**2 - 4  ', x**2 - 4),
    ('2*x + 1', 2*x + 1),
    ('2*(x + 1)', 2*(x + 1)),
    ('+x', x),
    ('-x / 2', -x / 2),
    ('1/2', sp.Rational(1, 2)),
    ('sqrt(x + 2)', sp.sqrt(x + 2)),
])
def test_parse_function(text, expected):
    assert parse_function(text, x) == expected


@pytest.mark.parametrize('text, message', [
    ('   ', 'Введите выражение'),
    ('x +', 'Неверная запись выражения'),
    ('y + 1', 'Неизвестная переменная'),
    ('x % 2', 'Неподдерживаемая операция'),
    ('sqrt(x, 2)', 'sqrt принимает один аргумент'),
    ('sin(x)', 'Неподдерживаемая операция'),
])
def test_parse_function_rejects_invalid_input(text, message):
    with pytest.raises(ValueError, match=message):
        parse_function(text, x)