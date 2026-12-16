from latex2sympy2 import LatexCalculator


def vision(image: str) -> None:
    pass


def solve(equation: str) -> str:
    calculator = LatexCalculator()
    return calculator.calculate(equation)
