gradebook = {"Liam": 92, "Emma": 98, "Nora": 82, "Alyessa": 62, "Lucas": 32}
for grade in gradebook:
    total =+ gradebook[grade]
lowest_student = min(gradebook, key=gradebook.get)
highest_student = max(gradebook, key=gradebook.get) 
if len(gradebook) > 0:
    average_grade = sum(gradebook.values()) / len(gradebook)
print(f"lowest grade: {lowest_student}")
print(f"highest grade: {highest_student}")
print(f"average grade: {average_grade}")
input_student = input("search for a student: ")
if input_student in gradebook:
    print(f"{input_student} has a grade of {gradebook[input_student]}")

