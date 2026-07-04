import inflect


def main():
    names = []
    while True:
        try:
            name = input("Name: ")
        except EOFError:
            break
        names.append(name)
    print(f"Adieu, adieu, to {farewell(names)}")


def farewell(names):
    p = inflect.engine()
    return p.join(names)


if __name__ == "__main__":
    main()
