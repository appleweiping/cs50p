import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.fullmatch(
        r"(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)",
        s,
    )
    if not match:
        raise ValueError("Invalid format")

    start_hour, start_min, start_period, end_hour, end_min, end_period = match.groups()
    start = to_24(start_hour, start_min, start_period)
    end = to_24(end_hour, end_min, end_period)
    return f"{start} to {end}"


def to_24(hour, minute, period):
    hour = int(hour)
    minute = int(minute) if minute else 0

    if hour < 1 or hour > 12 or minute > 59:
        raise ValueError("Time out of range")

    if period == "AM":
        if hour == 12:
            hour = 0
    else:  # PM
        if hour != 12:
            hour += 12

    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()
