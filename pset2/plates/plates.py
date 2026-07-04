def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Length must be 2-6 characters, all alphanumeric.
    if not (2 <= len(s) <= 6):
        return False
    if not s.isalnum():
        return False

    # Must start with at least two letters.
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    # Numbers, if present, must be at the end, contiguous, and the first
    # number may not be a 0.
    seen_digit = False
    for i, char in enumerate(s):
        if char.isdigit():
            if not seen_digit and char == "0":
                return False
            seen_digit = True
        elif seen_digit:
            # A letter appears after a digit has already been seen.
            return False

    return True


if __name__ == "__main__":
    main()
