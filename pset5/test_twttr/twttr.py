def main():
    print(shorten(input("Input: ")))


def shorten(word):
    vowels = "aeiou"
    return "".join(char for char in word if char.lower() not in vowels)


if __name__ == "__main__":
    main()
