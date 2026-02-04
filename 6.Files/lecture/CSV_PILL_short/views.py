import csv
import numpy as np

from PIL import Image


def main():

    # Open two files views.csv (reader) and analysis.csv (writer)
    with open("views.csv") as views, open("analysis.csv", "w") as analysis:
        reader = csv.DictReader(views)
        # Use the same column names as views.csv + brightness (in list format)
        writer = csv.DictWriter(analysis, fieldnames=reader.fieldnames + ["brightness"])

        for row in reader:
            # Add a brightness dict to the row from views, then write the full row to analysis
            row["brightness"] = round(calculate_brightness(f"{row['id']}.jpeg"), 2)
            writer.writerow(row)


def calculate_brightness(filename):
    with Image.open(filename) as image:
        brightness = np.mean(np.array(image.convert("L"))) / 255
    return brightness


if __name__ == "__main__":
    main()
