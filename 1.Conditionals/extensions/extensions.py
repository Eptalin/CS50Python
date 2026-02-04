def main():

    # Prompt user for filename
    f = input("File name: ").strip().lower()
    ext = f.split(".")[-1]

    # ---- CS50 Python Intended Method ----

    # if ext == 'gif':
    #     print('image/gif')
    # elif ext in ('jpg','jpeg'):
    #     print('image/jpeg')
    # elif ext == 'png':
    #     print('image/png')
    # elif ext == 'pdf':
    #     print('application/pdf')
    # elif ext == 'txt':
    #     print('text/plain')
    # elif ext == 'zip':
    #     print('application/zip')
    # else:
    #     print('application/octet-stream')

    # ---- Alternative Version Using Dictionary Lookup ----

    extensions = {
        "gif": "image/gif",
        "jpg": "image/jpeg",
        "jpeg": "image/jpeg",
        "png": "image/png",
        "pdf": "application/pdf",
        "txt": "text/plain",
        "zip": "application/zip",
    }

    # .get() takes a keyname, and a value to use if no key is found
    print(extensions.get(ext, "application/octet-stream"))


# Main Guard
if __name__ == "__main__":
    main()
