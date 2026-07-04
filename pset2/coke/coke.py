PRICE = 50
ACCEPTED = {5, 10, 25}


def main():
    due = PRICE
    while due > 0:
        print(f"Amount Due: {due}")
        coin = input("Insert Coin: ")
        try:
            coin = int(coin)
        except ValueError:
            continue
        if coin in ACCEPTED:
            due -= coin
    print(f"Change Owed: {-due}")


if __name__ == "__main__":
    main()
