import mysql.connector
from tabulate import tabulate

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="project"
)

cursor = con.cursor()

headers = ["Id", "Name", "Roll No", "Marks 1", "Marks 2", "Marks 3", "Grade", "Total", "Percentage"]


def insert_data(NAME, ROLLNO, MARKS1, MARKS2, MARKS3, GRADE, TOTAL, PERCENTAGE):
    cursor.execute("INSERT into record (NAME, ROLLNO, MARKS1, MARKS2, MARKS3, GRADE, TOTAL, PERCENTAGE) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", (NAME, ROLLNO, MARKS1, MARKS2, MARKS3, GRADE, TOTAL, PERCENTAGE))
    con.commit()
    print("DATA INSERT SUCCESSFULL!")


while True:
    print("\n1. ADD DATA")
    print("2. SHOW ALL DATA")
    print("3. SEARCH BY ROLLNO")
    print("4. DELETE BY ROLLNO")
    print("5. UPDATE BY ROLLNO")
    print("6. EXIT")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        NAME = input("ENTER YOUR NAME: ")
        ROLLNO = input("ENTER YOUR ROLLNO: ")
        MARKS1 = float(input("ENTER MARKS1: "))
        MARKS2 = float(input("ENTER MARKS2: "))
        MARKS3 = float(input("ENTER MARKS3: "))
        TOTAL = MARKS1 + MARKS2 + MARKS3
        PERCENTAGE = TOTAL / 3

        if PERCENTAGE >= 90:
            GRADE = "A+"
        elif PERCENTAGE >= 70:
            GRADE = "B"
        elif PERCENTAGE >= 40:
            GRADE = "C"
        else:
            GRADE = "F"

        insert_data(NAME, ROLLNO, MARKS1, MARKS2, MARKS3, GRADE, TOTAL, PERCENTAGE)

    elif choice == "2":
        cursor.execute("SELECT * FROM record")
        row = cursor.fetchall()
        print(tabulate(row, headers=headers, tablefmt="grid"))

    elif choice == "3":
        rollno = input("Enter roll no to search: ")
        cursor.execute("SELECT * FROM record WHERE ROLLNO = %s", (rollno,))
        row = cursor.fetchall()
        print(tabulate(row, headers=headers, tablefmt="grid"))

    elif choice == "4":
        rollno = input("Enter roll no to delete: ")
        cursor.execute("DELETE FROM record WHERE ROLLNO = %s", (rollno,))
        con.commit()
        print("Data Deleted Successfully")

    elif choice == "5":
        rollno = input("Enter roll no to update: ")

        # show old data
        cursor.execute("SELECT * FROM record WHERE ROLLNO = %s", (rollno,))
        row = cursor.fetchall()
        print(tabulate(row, headers=headers, tablefmt="grid"))

        print("What do you want to update?")
        print("1. Name")
        print("2. Roll No")
        print("3. Marks 1")
        print("4. Marks 2")
        print("5. Marks 3")
        what = input("Enter choice (press Enter to skip): ")

        if what == "":
            print("Nothing updated")

        elif what == "1":
            new = input("Enter new name: ")
            cursor.execute("UPDATE record SET NAME = %s WHERE ROLLNO = %s", (new, rollno))
            con.commit()
            print("Name Updated Successfully")

        elif what == "2":
            new = input("Enter new roll no: ")
            cursor.execute("UPDATE record SET ROLLNO = %s WHERE ROLLNO = %s", (new, rollno))
            con.commit()
            print("Roll No Updated Successfully")

        elif what == "3" or what == "4" or what == "5":
            new = float(input("Enter new marks: "))

            if what == "3":
                cursor.execute("UPDATE record SET MARKS1 = %s WHERE ROLLNO = %s", (new, rollno))
            elif what == "4":
                cursor.execute("UPDATE record SET MARKS2 = %s WHERE ROLLNO = %s", (new, rollno))
            else:
                cursor.execute("UPDATE record SET MARKS3 = %s WHERE ROLLNO = %s", (new, rollno))

            # get the marks again and calculate total, percentage, grade
            cursor.execute("SELECT MARKS1, MARKS2, MARKS3 FROM record WHERE ROLLNO = %s", (rollno,))
            data = cursor.fetchone()
            TOTAL = data[0] + data[1] + data[2]
            PERCENTAGE = TOTAL / 3

            if PERCENTAGE >= 90:
                GRADE = "A+"
            elif PERCENTAGE >= 70:
                GRADE = "B"
            elif PERCENTAGE >= 40:
                GRADE = "C"
            else:
                GRADE = "F"

            cursor.execute("UPDATE record SET TOTAL = %s, PERCENTAGE = %s, GRADE = %s WHERE ROLLNO = %s", (TOTAL, PERCENTAGE, GRADE, rollno))
            con.commit()
            print("Marks Updated Successfully")

        else:
            print("Invalid choice")

    elif choice == "6":
        print("Exiting SRMS. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-6.")