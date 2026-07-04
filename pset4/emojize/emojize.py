import sys

import emoji

# Ensure emoji print correctly regardless of the terminal's default codepage.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    text = input("Input: ")
    print("Output:", emoji.emojize(text, language="alias"))


if __name__ == "__main__":
    main()
