import matplotlib.pyplot as plt
import sympy as sp
from core.plotting import plot_function
from core.parser import parse_function
from pathlib import Path

def main():
    x = sp.Symbol('x', real=True)

    text = input('Введите f(x): ')
    try:
        expression = parse_function(text, x)
    except ValueError as error:
        print(f'Ошибка ввода: {error}')
        return

    fig = plot_function(expression, x)
    output_dir = Path('output')
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / 'graph.png', dpi=150)

    plt.show()

if __name__ == '__main__':
    main()