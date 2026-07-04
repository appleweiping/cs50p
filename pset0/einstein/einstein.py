def main():
    mass = int(input("Mass in kg: "))
    print(energy(mass))


def energy(mass):
    c = 300000000
    return mass * c ** 2


if __name__ == "__main__":
    main()
