students = ["harry", "bob", "sally"]

# Turn a list into a list of dictionaries
abbas = [{"name": student, "house": "abba"} for student in students]

# Create a dictionary where names are keys and "abba" is the value for each
# abbas = {student: "abba" for student in students}

print(abbas)