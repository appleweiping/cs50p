def main():
    percentage = get_percentage()
    print(gauge(percentage))


def get_percentage(prompt="Fraction: "):
    while True:
        try:
            return convert(input(prompt))
        except (ValueError, ZeroDivisionError):
            continue


def convert(fraction):
    x, y = fraction.split("/")
    x, y = int(x), int(y)
    percentage = round(x / y * 100)
    if not (0 <= percentage <= 100):
        raise ValueError("Percentage out of range")
    return percentage


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
