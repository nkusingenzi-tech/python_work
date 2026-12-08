students = ["Alice" , "Bob"]

new_student = ["Charlie" , "Mary"]

students = students + new_student

print(students)

for student in students:
    print(student)

students.append("David")
print(students)

students.clear()
print(students)