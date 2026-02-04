import csv

name = input("What's your name? ")
city = input("What's your home city? ")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "city"])
    writer.writerow({"name": name, "city": city})