import matplotlib.pyplot as plt
import sympy as sp
from core.plotting import plot_function
from pathlib import Path

def main():
    x = sp.Symbol('x', real=True)

    fig = plot_function(1 / x-1, x)
    output_dir = Path('output')
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / 'graph.png', dpi=150)

    plt.show()

if __name__ == '__main__':
    main()