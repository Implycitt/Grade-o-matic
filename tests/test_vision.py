from grade_o_matic.solver import vision


def test_vision() -> None:
    # addition_assertion = ""
    image: str = r"D:/dev/projects/Grade-o-matic/input/handwritten/addition_white.jpg"
    vision(image)
