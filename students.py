students = {
    1: ("Kiran", 20, "Male", "Tuni"),
    2: ("Sandeep", 19, "Male", "Kkd"),
    3: ("priyanka", 20, "Female", "Hyd"),
    4: ("Govindu", 21, "Male", "Rjy"),
    5: ("Swamy", 19, "Male", "Vsp"),
    6: ("Prasad",20, "Male", "Ankp"),
    7: ("Anu",18, "Female", "Eluru")
}

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        sid = input("Enter Student ID: ")

        if sid in students:
            print("Student ID already exists!")
        else:
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            gender = input("Enter Gender: ")
            address = input("Enter Address: ")

            students[sid] = [name, age, gender, address]

            print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No students found!")
        else:
            print("\n---------------- Student Details ----------------")
            print("+------------+----------------+-------+----------+----------------+")
            print("| Student ID | Name           | Age   | Gender   | Address        |")
            print("+------------+----------------+-------+----------+----------------+")

            for sid, details in students.items():
                print(f"| {sid:<10} | {details[0]:<14} | {details[1]:<5} | {details[2]:<8} | {details[3]:<14} |")

            print("+------------+----------------+-------+----------+----------------+")

    elif choice == "3":
        sid = input("Enter Student ID to update: ")

        if sid in students:
            students[sid][0] = input("Enter New Name: ")
            students[sid][1] = input("Enter New Age: ")
            students[sid][2] = input("Enter New Gender: ")
            students[sid][3] = input("Enter New Address: ")

            print("Student updated successfully!")
        else:
            print("Student not found!")

    elif choice == "4":
        sid = input("Enter Student ID to delete: ")

        if sid in students:
            del students[sid]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")#end of code