students = []
while True:
    print("[1] - add student")
    print("[2] - view student")
    print("[3] - search student")
    print("[4] - update student")
    print("[5] - delete student")
    print("[6] - exit")
    
    choice=int(input("choice: "))
    if choice == 1:
        print("-- Add student --")
        name = input("Enter Name: ")
        age = int(input("Enter age: "))
        course =input("Enter course: ")
        student_Id = int(input("Enter Student Number: "))
        grade = (input("Grade: "))
        student = {
                'name': name,
                'age': age,
                'course': course,
                'stud_id': student_Id,
                'grade': grade
                

            }
        students.append(student)
        print("Input Success!")

    elif choice== 2:
        print("-- Student list --")
        for s in students:
            print(f"Name: {s['name']}, Age: {s['age']}, Student Id: {s['stud_id']}, Grade: {s['grade']}, Course: {s['course']}")

    elif choice == 3:
        print("-- student ID search --")
        search_id = int(input("Enter student number to search: "))
        found = False  

        for s in students:
            if s['stud_id'] == search_id:
                print(f"Name: {s['name']}, Age: {s['age']}, Course: {s['course']}, Student Id: {s['stud_id']}, Grade: {s['grade']}")
                found = True
    
    elif choice == 4:
        print("-- Update Student --")
        update_id = int(input("Enter student ID to update: "))
        found = False
        for student in students:
            if student['stud_id'] == update_id:
                print("Current details:")
                print(f"Name: {student['name']}, Age: {student['age']}, Course: {student['course']}, Student Id: {student['stud_id']}, Grade: {student['grade']}")
                new_name = input("Enter new Name (leave blank to keep current): ")
                if new_name:
                    student['name'] = new_name
                new_age = input("Enter new Age (leave blank to keep current): ")
                if new_age:
                    student['age'] = int(new_age)
                new_course = input("Enter new Course (leave blank to keep current): ")
                if new_course:
                    student['course'] = new_course
                new_grade = input("Enter new Grade (leave blank to keep current): ")
                if new_grade:
                    student['grade'] = new_grade
                print("Student Updated Successfully!")
                found = True
                break
       
        if not found:
            print("Student not found.")
        
    elif choice == 5:
        print("--Delete Student--")
        delete_id = int(input("Enter student ID to delete: "))
        found = False
        for student in students:
            if student["stud_id"] == delete_id:
             students.remove(student)
            print("Student Deleted Succesfully!")
            found = True
            break
       
        if not found:
            print("Student not found.")
   
    elif choice == 6:
         print("byeee nigga")
         break