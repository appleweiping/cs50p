def main():
    expression = input("Expression: ")
    print(f"{evaluate(expression):.1f}")


def evaluate(expression):
    x, y, z = expression.split(" ")
    x, z = int(x), int(z)
    if y == "+":
        return x + z
    elif y == "-":
        return x - z
    elif y == "*":
        return x * z
    elif y == "/":
        return x / z
    else:
        raise ValueError(f"Unknown operator: {y}")


if __name__ == "__main__":
    main()
