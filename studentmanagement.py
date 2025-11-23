students = {}

while True:
    print("\n STUDENT MANAGEMENT APP")
    print("1.Add student")
    print("2.View student")
    print("3.View All students")
    print("4.Update Student")
    print("5.Count Student")
    print("6.Search Student")
    print("7.Delete Student")
    print("8.EXIT")

    choice = input("ENTER YOUR CHOICE: ")

    # ADD STUDENT
    if choice == "1":
        sid = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        marks = input("Enter Marks: ")
        students[sid] = {"name": name, "marks": marks}
        print("STUDENT ADDED!")

    # VIEW STUDENT BY ID
    elif choice == "2":
        sid = input("ENTER STUDENT ID: ")
        if sid in students:
            print("ID:", sid)
            print("Name:", students[sid]["name"])
            print("Marks:", students[sid]["marks"])
        else:
            print("Student not found!")

    # VIEW ALL STUDENTS
    elif choice == "3":
        if not students:
            print("No student records available.")
        else:
            for sid, info in students.items():
                print("\nID:", sid)
                print("Name:", info["name"])
                print("Marks:", info["marks"])

    # UPDATE STUDENT
    elif choice == "4":
        sid = input("Enter Student ID to update: ")
        if sid in students:
            new_name = input("Enter new name: ")
            new_marks = input("Enter new marks: ")
            students[sid] = {"name": new_name, "marks": new_marks}
            print("Student updated!")
        else:
            print("Student not found!")

    # COUNT STUDENTS
    elif choice == "5":
        print(f"Total students: {len(students)}")

    # SEARCH BY NAME (partial match)
    elif choice == "6":
        searchname = input("Enter name to search: ").lower()
        found = False

        for sid, info in students.items():
            if searchname in info["name"].lower():
                print(f"Found → ID: {sid}, Name: {info['name']}, Marks: {info['marks']}")
                found = True

        if not found:
            print("Student not found!")

    # DELETE STUDENT BY ID
    elif choice == "7":
        sid = input("Enter student ID to delete: ")
        if sid in students:
            del students[sid]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # EXIT
    elif choice == "8":
        print("Good Bye... Closing the program.")
        break

    else:
        print("Invalid Input!")
