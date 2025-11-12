from collections import namedtuple
Student = namedtuple("Student", "name age")
raj = Student("Raj", 28)
print(raj.name)
print(raj.age)