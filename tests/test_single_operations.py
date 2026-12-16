from grade_o_matic.solver import solve, vision


def test_sanity() -> None:
    assert solve("5 + 3")


def test_add() -> None:
    image: str = r"D:/dev/projects/Grade-o-matic/input/handwritten/addition_correct.jpg"
    vision(image)
