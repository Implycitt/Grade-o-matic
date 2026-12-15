from . import solver


def main():
    image: str = "d:/dev/projects/grade-o-matic/input/handwritten/addition.jpg"
    print(solver.vision(image))


if __name__ == "__main__":
    main()
