import random

PROBLEMS = 10
TRIES = 3


def main():
    level = get_level()
    score = 0
    for _ in range(PROBLEMS):
        x = generate_integer(level)
        y = generate_integer(level)
        answer = x + y
        for _ in range(TRIES):
            try:
                guess = int(input(f"{x} + {y} = "))
            except ValueError:
                print("EEE")
                continue
            if guess == answer:
                score += 1
                break
            print("EEE")
        else:
            print(f"{x} + {y} = {answer}")
    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
        if level in (1, 2, 3):
            return level


def generate_integer(level):
    if level not in (1, 2, 3):
        raise ValueError("Level must be 1, 2, or 3")
    if level == 1:
        return random.randint(0, 9)
    return random.randint(10 ** (level - 1), 10 ** level - 1)


if __name__ == "__main__":
    main()
