import random
import sys

from pyfiglet import Figlet


def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    args = sys.argv[1:]
    if len(args) == 0:
        font = random.choice(fonts)
    elif len(args) == 2 and args[0] in ("-f", "--font"):
        font = args[1]
        if font not in fonts:
            sys.exit("Invalid font")
    else:
        sys.exit("Invalid usage")

    figlet.setFont(font=font)
    text = input("Input: ")
    print(figlet.renderText(text))


if __name__ == "__main__":
    main()
