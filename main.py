import matplotlib.pyplot as plt
import sympy as sp
from core.plotting import plot_function
from core.parser import parse_function
from pathlib import Path
import json
from core.analysis import analyze_function
from core.report import to_json_data

def main():
    x = sp.Symbol('x', real=True)

    text = input('Введите f(x): ')
    try:
        expression = parse_function(text, x)
    except ValueError as error:
        print(f'Ошибка ввода: {error}')
        return

    result = analyze_function(expression, x)
    fig = plot_function(expression, x, analysis=result)
    output_dir = Path('output')
    output_dir.mkdir(parents=True, exist_ok=True)

    report_path = output_dir / 'analysis.json'

    with report_path.open('w', encoding='utf-8') as file:
        json.dump(to_json_data(result), file, ensure_ascii=False, indent=4)
    fig.savefig(output_dir / 'graph.png', dpi=150)

    plt.show()

if __name__ == '__main__':
    main()