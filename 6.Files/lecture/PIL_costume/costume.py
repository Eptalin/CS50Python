import sys
from PIL import Image

images = []

# Start after argv[1]
for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(  # We create the new file by adding to images[0]
    "costume.gif",  # Define a name for the new file
    save_all=True,  # ...?
    append_images=[images[1]],  # List the images we want to append to images[0]
    duration=200,  # How many ms we want it to take
    loop=0,  # Loop indefinitely
)
