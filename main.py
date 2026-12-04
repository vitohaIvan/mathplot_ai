import matplotlib.pyplot as plt
import sympy as sp
from core.plotting import plot_function
from core.parser import parse_function
from pathlib import Path
import json
from core.analysis import analyze_function
from core.report import to_json_data
from openai import APIError
from core.ai_explainer import explain_analysis

def main():
    x = sp.Symbol('x', real=True)

    text = input('Введите f(x): ')
    try:
        expression = parse_function(text, x)
    except ValueError as error:
        print(f'Ошибка ввода: {error}')
        return

    result = analyze_function(expression, x)
    parsed_formula = sp.sstr(expression)
    print(f'Распознано: f(x) = {parsed_formula}')
    print('\nРезультаты для сверки')
    print("f'(x)  =", result['first_derivative'])
    print("f''(x) =", result['second_derivative'])

    for k, b in result['oblique_asymptotes']:
        print('Наклонная асимптота: y =', k*x + b)

    increasing, decreasing = result['first_derivative_signs']
    print('Возрастает:', increasing if increasing else 'нет')
    print('Убывает:', decreasing if decreasing else 'нет')
    fig = plot_function(expression, x, analysis=result)
    output_dir = Path('output')
    output_dir.mkdir(parents=True, exist_ok=True)

    report_path = output_dir / 'analysis.json'

    with report_path.open('w', encoding='utf-8') as file:
        json.dump(to_json_data(result), file, ensure_ascii=False, indent=4)
    fig.savefig(output_dir / 'graph.png', dpi=150)

    answer = input('Показать объяснение ИИ? [д/Н]: ').strip().lower()

    if answer in ('д', 'да'):
        try:
            report_json = report_path.read_text(encoding='utf-8')
            explanation = explain_analysis(parsed_formula, report_json)
            explanation = (
                explanation
                .replace(r'\(', '$')
                .replace(r'\)', '$')
                .replace(r'\[', '$$')
                .replace(r'\]', '$$')
            )

            first = sp.latex(result['first_derivative'])
            second = sp.latex(result['second_derivative'])

            markdown_path = output_dir / 'analysis.md'
            markdown_path.write_text(
                '# Исследование функции\n\n'
                f'$$f(x) = {sp.latex(expression)}$$\n\n'
                '## Производные для сверки\n\n'
                f'$$f\'(x) = {first}$$\n\n'
                f'$$f\'\'(x) = {second}$$\n\n'
                '## Подробное объяснение\n\n'
                f'{explanation}\n',
                encoding='utf-8',
            )
            print(f'Отчёт сохранён: {markdown_path}')
        except (APIError, RuntimeError) as error:
            print(f'Ошибка ИИ ({type(error).__name__}): {error}')
            body = getattr(error, 'body', None)
            if body:
                print('Ответ NVIDIA:', body)
        
    plt.show()

if __name__ == '__main__':
    main()