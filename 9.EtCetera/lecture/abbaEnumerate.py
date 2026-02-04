students = ["harry", "bob", "sally"]

# enumerate() automatically indexes into students[0], etc.
for i, student in enumerate(students):
    print(i + 1, student)