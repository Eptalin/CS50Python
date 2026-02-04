import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    pattern = r"""
        <iframe             # Literaly '<iframe'
        .*?src=\"           # Consume everything until the first 'src="'
        (?:https?://)?      # Optional 'http://' or 'https://'
        (?:www\.)?          # Optional 'www.'
        youtube\.com/embed/ # Youtube embed path
        ([\w-]+)            # Capture the video id
        \"                  # Closing "
    """

    if not (match := re.search(pattern, s, re.I | re.VERBOSE)):
        return "None"
    
    return f"https://youtu.be/{match.group(1)}"


if __name__ == "__main__":
    main()
