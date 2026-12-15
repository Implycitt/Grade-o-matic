from typing import Any, Dict, List

from pix2text import Pix2Text
from latex2sympy2 import LatexCalculator

def vision(image: str) -> (str | List[str] | Dict[str, Any] | List[Dict[str, Any]]):
  p2t = Pix2Text()
  return p2t.recognize_formula(image)

def solve(equation: str) -> str:
  calculator = LatexCalculator()
  return calculator.calculate(equation)