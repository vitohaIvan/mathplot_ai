import sympy as sp


def to_json_data(value: object) -> object:
    """Преобразует результат анализа в данные для JSON."""
    if isinstance(value, dict):
        return {key: to_json_data(item) for key, item in value.items()}

    if isinstance(value, (tuple, list)):
        return [to_json_data(item) for item in value]

    if value is sp.S.EmptySet:
        return []

    if isinstance(value, (set, sp.FiniteSet)):
        return [to_json_data(item) for item in sorted(value, key=str)]

    if isinstance(value, sp.Integer):
        return int(value)

    if isinstance(value, sp.Basic):
        return str(value)

    return value