def main():
    time = input("What time is it? ")
    hours = convert(time)
    if 7.0 <= hours <= 8.0:
        print("breakfast time")
    elif 12.0 <= hours <= 13.0:
        print("lunch time")
    elif 18.0 <= hours <= 19.0:
        print("dinner time")


def convert(time):
    time = time.strip().lower()
    meridiem = None
    if time.endswith(("a.m.", "am")):
        meridiem = "am"
        time = time.replace("a.m.", "").replace("am", "").strip()
    elif time.endswith(("p.m.", "pm")):
        meridiem = "pm"
        time = time.replace("p.m.", "").replace("pm", "").strip()

    hours, minutes = time.split(":")
    hours, minutes = int(hours), int(minutes)

    if meridiem == "am" and hours == 12:
        hours = 0
    elif meridiem == "pm" and hours != 12:
        hours += 12

    return hours + minutes / 60


if __name__ == "__main__":
    main()
