from typing import Any

from latex2sympy2 import LatexCalculator
from pix2text import Pix2Text


def vision(image: str) -> str | list[str] | dict[str, Any] | list[dict[str, Any]]:
    p2t = Pix2Text()
    return p2t.recognize_formula(image)


def solve(equation: str) -> str:
    calculator = LatexCalculator()
    return calculator.calculate(equation)
