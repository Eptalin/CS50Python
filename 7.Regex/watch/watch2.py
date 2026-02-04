
import re
import sys



def main():
    print(parse(input("HTML: ")))



def parse(s):
    #check if "youtube.com" is within src code link
    pattern = r"https?://(?:www.)?[youtube.com/embed/]+([a-zA-Z0-9]+)"
    match = re.search(pattern, s)
    #if "youtube.com" is found return URL
    if match:
        video_ID = match.group(1)
        new_URL = f"https://youtu.be/{video_ID}"
        return new_URL


    #else return None
    else:
        return None


if __name__ == "__main__":
    main()