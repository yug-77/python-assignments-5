std_marks = {
    "yug" : 92,
    "soham" : 33,
    "punam" : 23,
    "vedant" : 89
}
name = input("Enter the name of the student:")
if(name in std_marks):
    print(f"{name}'s marks:",std_marks[name])
else:
    print("Student not found")