import os
import sys

from PIL import Image, ImageOps

SHIRT = os.path.join(os.path.dirname(__file__), "shirt.png")
ALLOWED = (".jpg", ".jpeg", ".png")


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    infile, outfile = sys.argv[1], sys.argv[2]

    in_ext = os.path.splitext(infile)[1].lower()
    out_ext = os.path.splitext(outfile)[1].lower()

    if in_ext not in ALLOWED or out_ext not in ALLOWED:
        sys.exit("Invalid input")
    if in_ext != out_ext:
        sys.exit("Input and output have different extensions")

    try:
        overlay(infile, outfile)
    except FileNotFoundError:
        sys.exit("Input does not exist")


def overlay(infile, outfile):
    shirt = Image.open(SHIRT)
    photo = Image.open(infile)
    photo = ImageOps.fit(photo, shirt.size)
    photo.paste(shirt, shirt)
    photo.save(outfile)


if __name__ == "__main__":
    main()
