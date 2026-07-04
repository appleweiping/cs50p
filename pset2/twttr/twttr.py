VOWELS = "aeiou"


def main():
    text = input("Input: ")
    print(shorten(text))


def shorten(word):
    return "".join(char for char in word if char.lower() not in VOWELS)


if __name__ == "__main__":
    main()
