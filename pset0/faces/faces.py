import sys

# Ensure emoji print correctly regardless of the terminal's default codepage.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    print(convert(input("")))


def convert(text):
    return text.replace(":)", "\U0001F642").replace(":(", "\U0001F641")


if __name__ == "__main__":
    main()
