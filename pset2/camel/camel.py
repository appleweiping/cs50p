def main():
    camel = input("camelCase: ")
    print("snake_case:", convert(camel))


def convert(camel):
    result = []
    for char in camel:
        if char.isupper():
            result.append("_")
            result.append(char.lower())
        else:
            result.append(char)
    return "".join(result)


if __name__ == "__main__":
    main()
