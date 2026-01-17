student_names = []
attendance = []
marks =[]


total_students = input("How many students in your class: ")
while total_students.isdigit() == False:
    print(f"{total_students} is not a valid number")
    total_students = input("How many students in your class: ")

total_students = int(total_students)

for student in range(total_students):
    student_name = input("Enter student name: ")
    while student_name.isalpha() == False:
        print(f"{student_name} is not a valid name")
        student_name = input("Enter student name: ")
    student_names.append(student_name)
    student_attendance = int(input("Enter student attendance between 0 - 100: "))
    while student_attendance <0 or student_attendance >100:
        print(f"{student_attendance} is invalid.")
        student_attendance = int(input("Enter student attendance between 0 - 100: "))
    attendance.append(student_attendance)
    student_mark=[]
    for mark in range(3):
        student_mark.append(int(input("Enter student mark between 0 - 100: ")))
        while student_mark[-1] < 0 or student_mark[-1] > 100:
            print(f"{student_mark[-1]} is invalid.")
            student_mark[-1] = int(input("Enter student mark between 0 - 100: "))
    marks.append(student_mark)

print("---------------------")
print ("Student Performance and Attendance")
print("---------------------")
average_classlist=[]
for counter in range(total_students):
    total = 0
    print(student_names[counter])

    for counter2 in marks[counter]:
        print(counter2)
        total += counter2
    average = total / 3
    print(f"Average marks: {average:.2f}%")
    average_classlist.append(average)
    print(f"Your Attendance: {attendance[counter]:.1f}")
    if attendance[counter] > 50 and average > 50:
        print("You Pass")
    else:
        print("You Fail")

Print("------------")
print ("Class Statistics")
print("------------")

for counter in range(total_students):
    total = 0
class_average = sum(average_classlist)/len(average_classlist)
print(f"Class Average = {class_average:.2f}%")

pass_fail_counter=0
for counter3 in range(total_students):
    if attendance[counter3]>50:
        pass_fail_counter+=1
print(f"{pass_fail_counter} has passed your class out of {total_students} students.")







