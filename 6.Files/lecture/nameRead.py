names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"Hello, {name}")


# ---- Compact Way just to Print Each Name ----

# with open("names.txt") as file:
#     for line in sorted(file):
#         print(f"Hello, {line.rstrip()}")