from PIL import Image, ImageFilter


def main():
    # Open image and store it in variable
    with Image.open("in.jpeg") as img:
        
        # Print size in pixels and image format
        print(img.size)
        print(img.format)

        # Rotate image 180 degrees
        img = img.rotate(180)
        # Apply the blur filter
        img = img.filter(ImageFilter.FIND_EDGES)

        # Save image as out.jpeg
        img.save("out.jpeg")


if __name__ == "__main__":
    main()