import re


def main():

    url = input("URL: ").strip()

    # substitute the pattern with nothing
    # username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)

    if matches := re.search(r"^(?:https?://)?(?:www\.)?twitter\.com/(\w+)", url, re.I):
        print(f"Username: {matches.group(1)}")
    else:
        print(f"Invalid input")
    


    


if __name__ == "__main__":
    main()

# https://twitter.com/davidjmalan
# http://www.twitter.com/davidjmalan