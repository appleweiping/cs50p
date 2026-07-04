def main():
    percentage = get_percentage()
    print(gauge(percentage))


def get_percentage():
    while True:
        try:
            fraction = input("Fraction: ")
            x, y = fraction.split("/")
            x, y = int(x), int(y)
            percentage = round(x / y * 100)
        except (ValueError, ZeroDivisionError):
            continue
        if 0 <= percentage <= 100:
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
