import requests
import sys

def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")
    
    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")
    
    response = requests.get('https://rest.coincap.io/v3/assets/bitcoin?apiKey=a5064a5ab64cf257f618e120f421f48b39e967ab36dbc13c77ba2398282637c7')
    content = response.json()
    value = float(content['data']['priceUsd']) * n

    print(f"${value:,.4f}")


main()