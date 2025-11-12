students = [("Raj", 85), ("Simran", 92), ("Rahul", 78)]
sorted_stu = sorted(students, key=lambda x: x[1], reverse=True)
print(sorted_stu)