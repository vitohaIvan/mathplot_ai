import ast
import operator

import sympy as sp

def parse_function(text: str, variable: sp.Symbol) -> sp.Expr:
    text = text.strip()
    if not text:
        raise ValueError('Введите выражение')
    try:
        tree = ast.parse(text, mode='eval')
    except SyntaxError as error:
        raise ValueError('Неверная запись выражения') from error
    
    binary_operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
    }

    def convert(node: ast.AST) -> sp.Expr:
        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return sp.sympify(node.value)
        if isinstance(node, ast.Name):
            if node.id == variable.name:
                return variable
            raise ValueError(f'Неизвестная переменная: {node.id}')
        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.UAdd):
                return convert(node.operand)
            if isinstance(node.op, ast.USub):
                return -convert(node.operand)
        if isinstance(node, ast.BinOp):
            operation = binary_operations.get(type(node.op))
            if operation is not None:
                return operation(convert(node.left), convert(node.right))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == 'sqrt':
                if len(node.args) != 1 or node.keywords:
                    raise ValueError('sqrt принимает один аргумент')
                return sp.sqrt(convert(node.args[0]))

        raise ValueError('Неподдерживаемая операция или запись')

    return convert(tree.body)
