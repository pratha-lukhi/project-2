print("Welcome to the Student Data Organizer!")

students = [
    {"ID":1 , "Name":"Alice", "Age":20, "Grade":"B+", "Date of Birth":2002-5-14, "Subjects":"Maths, Science, English"},
    {"ID":2 , "Name":"Bob", "Age":20, "Grade":"A", "Date of Birth":2003-5-20, "Subjects":"Sanskrit, Gujarati, Social"}
]


while True:
    print("Selete an option")
    print("1. Add student")
    print("2. Display all student")
    print("3. Update student information")
    print("4. Delete student")
    print("5. Display subject offered")
    print("6. Exit")


    choice=int(input("Enter your choice : "))


    if choice == 1:
        student_id=int(input("Enter student id : "))
        name=input("Enter student name : ")
        age=int(input("Enter student age : "))
        grade=input("Enter student grade : ")
        dob=input("Enter student dob : ")
        subject=input("Enter student subject : ")

        new_student={
            "ID":student_id,
            "Name":name,
            "Age":age,
            "Grade":grade,
            "Date of birth":dob,
            "Subject":subject
        }


        students.append(new_student)
        print("Student added successfully!")
        print("Updated list",students)



    if choice == 2:
        for student in students:
            print("ID:",student["ID"], "Name :",student["Name"],"Age :",student["Age"],"Grade :",student["Grade"],"Date of Birth :",student["Date of Birth"],"Subject :",student["Subjects"],sep=" | ")




    if choice == 3:
        student_id=int(input("Enter student id : "))
        found=False


        for student in students:
            if student["ID"]==student_id:
                student["Age"]==int(input("Enter student new age : "))
                student["Subjects"]==input("Enter student new subjects : ")
                found=True
                print("list updated successfully!")
                break

        print("Updated Student List :",students)


        if found == False:
            print("Student with this id not exists")  


    elif choice == 4:
        student_id=int(input("Enter student id to delete : "))
        found=False


        for student in students:
            if student["ID"]==student_id:
                students.remove(student)
                found=True
                print("Studemt removed successfully!")
                break    

        print("student list after removing:",students) 

        if found==False:
            print("student with this id not exists")
    

    elif choice == 5:
        new_student={"Maths","English","Account","Science","english","Maths","History","Economics","Management","Computer"}
        print("These are the subjects you can select :" ,new_student)

    elif choice == 6:
        print("Thank you for using the programme!")
        break

    else:
        print("Invalid choice ! Please enter a number from 1 to 6")    