# print(f"Hello, {name}")


name = input("What's your name? ")

# 'with' will close the file automatically
# "a" is append mode
with open("names.txt", "a") as file:
    file.write(f"{name}\n")