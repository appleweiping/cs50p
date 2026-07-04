import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    infile, outfile = sys.argv[1], sys.argv[2]

    try:
        with open(infile) as source:
            reader = csv.DictReader(source)
            rows = list(reader)
    except FileNotFoundError:
        sys.exit(f"Could not read {infile}")

    with open(outfile, "w", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=["first", "last", "house"])
        writer.writeheader()
        for row in rows:
            last, first = row["name"].split(", ")
            writer.writerow({"first": first, "last": last, "house": row["house"]})


if __name__ == "__main__":
    main()
