import sys

import requests

# The original CS50P assignment queried CoinDesk's public Bitcoin Price Index.
# That endpoint has since been retired, so we fall back to the CoinGecko public
# API (no key required) to obtain a live USD price.
API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = float(data["bitcoin"]["usd"])
    except (requests.RequestException, KeyError, ValueError):
        sys.exit("Could not retrieve Bitcoin price")

    total = amount * rate
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()
