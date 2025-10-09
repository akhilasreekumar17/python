import sqlite3
from datetime import datetime
from tabulate import tabulate
import os

# ------------------------------
# Database Setup
# ------------------------------
def create_db():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    # Rooms Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Rooms (
            RoomID INTEGER PRIMARY KEY AUTOINCREMENT,
            RoomNumber TEXT UNIQUE NOT NULL,
            Type TEXT,
            Rent REAL,
            Capacity INTEGER,
            Occupied INTEGER DEFAULT 0
        )
    """)

    # Students Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            StudentID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Age INTEGER,
            Course TEXT,
            Contact TEXT,
            RoomID INTEGER,
            FOREIGN KEY(RoomID) REFERENCES Rooms(RoomID)
        )
    """)

    # Transactions Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Transactions (
            TransactionID INTEGER PRIMARY KEY AUTOINCREMENT,
            StudentID INTEGER,
            StudentName TEXT,
            RoomID INTEGER,
            CheckInDate TEXT,
            CheckOutDate TEXT,
            FOREIGN KEY(StudentID) REFERENCES Students(StudentID),
            FOREIGN KEY(RoomID) REFERENCES Rooms(RoomID)
        )
    """)

    # Staff Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Staff (
            StaffID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Role TEXT,
            Contact TEXT
        )
    """)

    # Payments Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Payments (
            PaymentID INTEGER PRIMARY KEY AUTOINCREMENT,
            StudentID INTEGER,
            Amount REAL,
            PaymentDate TEXT,
            PaymentStatus TEXT,
            FOREIGN KEY(StudentID) REFERENCES Students(StudentID)
        )
    """)

    conn.commit()
    conn.close()


# ------------------------------
# Admin Functions
# ------------------------------
def add_room():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    room_number = input("Enter Room Number: ")
    cursor.execute("SELECT * FROM Rooms WHERE RoomNumber = ?", (room_number,))
    existing = cursor.fetchone()

    if existing:
        print("Room number already exists! Please enter a different one.")
        conn.close()
        return

    room_type = input("Enter Room Type (Single/Double/Triple): ")
    rent = float(input("Enter Rent: "))

    if room_type.lower() == "single":
        capacity = 1
    elif room_type.lower() == "double":
        capacity = 2
    elif room_type.lower() == "triple":
        capacity = 3
    else:
        print("Invalid room type!")
        conn.close()
        return

    cursor.execute("""
        INSERT INTO Rooms (RoomNumber, Type, Rent, Capacity, Occupied)
        VALUES (?, ?, ?, ?, 0)
    """, (room_number, room_type.capitalize(), rent, capacity))

    conn.commit()
    conn.close()
    print("Room added successfully!")


def view_rooms():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT RoomNumber, Type, Rent, Capacity, Occupied, Capacity-Occupied AS Available FROM Rooms")
    rows = cursor.fetchall()
    conn.close()
    headers = ["RoomNumber", "Type", "Rent", "Capacity", "Occupied", "Available"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


def add_student():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course/Year: ")
    contact = input("Enter Contact Number: ")

    view_rooms()
    room_number = input("Enter Room Number to assign: ")

    cursor.execute("SELECT RoomID, Capacity, Occupied FROM Rooms WHERE RoomNumber=?", (room_number,))
    room = cursor.fetchone()

    if room:
        room_id, capacity, occupied = room
        available = capacity - occupied
        if available > 0:
            cursor.execute("INSERT INTO Students (Name, Age, Course, Contact, RoomID) VALUES (?,?,?,?,?)",
                           (name, age, course, contact, room_id))
            student_id = cursor.lastrowid
            cursor.execute("UPDATE Rooms SET Occupied=Occupied+1 WHERE RoomID=?", (room_id,))
            checkin_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute("INSERT INTO Transactions (StudentID, StudentName, RoomID, CheckInDate) VALUES (?,?,?,?)",
                           (student_id, name, room_id, checkin_date))
            print(f" Student {name} added and assigned to Room {room_number} successfully!")
        else:
            print(f"Room {room_number} is full!")
    else:
        print("Room Number not found!")

    conn.commit()
    conn.close()


def view_students():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.StudentID, s.Name, s.Age, s.Course, s.Contact, r.RoomNumber
        FROM Students s LEFT JOIN Rooms r ON s.RoomID = r.RoomID
    """)
    rows = cursor.fetchall()
    conn.close()
    headers = ["StudentID", "Name", "Age", "Course", "Contact", "RoomNumber"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


def delete_student():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    try:
        student_id = int(input("Enter StudentID to delete: "))
    except ValueError:
        print(" Invalid input! Please enter a numeric StudentID.")
        return

    cursor.execute("SELECT RoomID, Name FROM Students WHERE StudentID=?", (student_id,))
    student = cursor.fetchone()

    if not student:
        print(f" No student found with ID {student_id}. Deletion not possible.")
        conn.close()
        return

    room_id, student_name = student

    cursor.execute("DELETE FROM Students WHERE StudentID=?", (student_id,))
    conn.commit()
    print(f" Student '{student_name}' with ID {student_id} deleted successfully!")

    if room_id:
        cursor.execute("UPDATE Rooms SET Occupied = Occupied - 1 WHERE RoomID=?", (room_id,))
        cursor.execute("UPDATE Transactions SET CheckOutDate = datetime('now') WHERE StudentID=? AND CheckOutDate IS NULL", (student_id,))
        conn.commit()

    conn.close()


def add_staff():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    name = input("Enter Staff Name: ")
    role = input("Enter Role (Warden/Maintenance/Mess): ")
    contact = input("Enter Contact Number: ")
    cursor.execute("INSERT INTO Staff (Name, Role, Contact) VALUES (?,?,?)", (name, role, contact))
    conn.commit()
    conn.close()
    print("Staff added successfully!")


def view_staff():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Staff")
    rows = cursor.fetchall()
    conn.close()
    headers = ["StaffID", "Name", "Role", "Contact"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


def delete_staff():
    try:
        staff_id = int(input("Enter StaffID to delete: "))
    except ValueError:
        print("Invalid input. StaffID must be a number.")
        return

    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Staff WHERE StaffID=?", (staff_id,))
    if cursor.rowcount == 0:
        print(f"No staff found with StaffID {staff_id}.")
    else:
        print("Staff deleted successfully!")
    conn.commit()
    conn.close()


def view_transactions():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT TransactionID, StudentName, r.RoomNumber, CheckInDate, CheckOutDate
        FROM Transactions t
        LEFT JOIN Rooms r ON t.RoomID = r.RoomID
    """)
    rows = cursor.fetchall()
    conn.close()
    headers = ["TransactionID", "StudentName", "RoomNumber", "CheckInDate", "CheckOutDate"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


def view_payments():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Payments")
    rows = cursor.fetchall()
    conn.close()
    headers = ["PaymentID", "StudentID", "Amount", "PaymentDate", "PaymentStatus"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


def add_payment():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    student_id = int(input("Enter StudentID: "))
    cursor.execute("SELECT * FROM Students WHERE StudentID = ?", (student_id,))
    student = cursor.fetchone()
    if not student:
        print(" Student does not exist. Cannot add payment.")
        conn.close()
        return

    amount = float(input("Enter Amount: "))
    payment_date = input("Enter Payment Date (YYYY-MM-DD) or leave blank ")
    if not payment_date:
        payment_date = datetime.now().strftime("%Y-%m-%d")
    status = input("Enter Payment Status (Paid/Unpaid): ").capitalize()

    cursor.execute(
        "INSERT INTO Payments (StudentID, Amount, PaymentDate, PaymentStatus) VALUES (?,?,?,?)",
        (student_id, amount, payment_date, status)
    )
    conn.commit()
    conn.close()
    print(" Payment added successfully!")


def update_payment():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    payment_id = int(input("Enter PaymentID to update: "))
    status = input("Enter new status (Paid/Unpaid): ").capitalize()

    cursor.execute("UPDATE Payments SET PaymentStatus = ? WHERE PaymentID = ?", (status, payment_id))
    if cursor.rowcount == 0:
        print(" No payment found with that PaymentID.")
    else:
        print(" Payment updated successfully!")

    conn.commit()
    conn.close()


# ------------------------------
# Student Functions
# ------------------------------
def request_room(student_id):
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    cursor.execute("SELECT Name, RoomID FROM Students WHERE StudentID=?", (student_id,))
    student = cursor.fetchone()
    if not student:
        print(" Student not found! Please contact admin.")
        conn.close()
        return
    student_name, current_room = student

    if current_room is not None:
        print(" You already have a room assigned! Please vacate it first.")
        conn.close()
        return

    view_rooms()
    room_number = input("Enter Room Number to request: ")

    cursor.execute("SELECT RoomID, Capacity, Occupied FROM Rooms WHERE RoomNumber=?", (room_number,))
    room = cursor.fetchone()
    if not room:
        print(" Room not found!")
        conn.close()
        return

    room_id, capacity, occupied = room
    available = capacity - occupied
    if available <= 0:
        print(f" Room {room_number} is full!")
        conn.close()
        return

    cursor.execute("UPDATE Students SET RoomID=? WHERE StudentID=?", (room_id, student_id))
    cursor.execute("UPDATE Rooms SET Occupied=Occupied+1 WHERE RoomID=?", (room_id,))

    checkin_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO Transactions (StudentID, StudentName, RoomID, CheckInDate) VALUES (?,?,?,?)",
                   (student_id, student_name, room_id, checkin_date))

    conn.commit()
    conn.close()
    print(f" Room {room_number} successfully assigned to {student_name}!")


def vacate_room(student_id):
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    cursor.execute("SELECT RoomID FROM Students WHERE StudentID=?", (student_id,))
    result = cursor.fetchone()
    if result:
        room_id = result[0]
        if room_id:
            cursor.execute("UPDATE Rooms SET Occupied=Occupied-1 WHERE RoomID=?", (room_id,))
            cursor.execute("UPDATE Students SET RoomID=NULL WHERE StudentID=?", (student_id,))
            checkout_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute("UPDATE Transactions SET CheckOutDate=? WHERE StudentID=? AND CheckOutDate IS NULL",
                           (checkout_date, student_id))
            print(" Room vacated successfully!")
        else:
            print(" You are not assigned any room!")
    else:
        print(" Student not found!")

    conn.commit()
    conn.close()


def view_my_transactions(student_id):
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT TransactionID, StudentName, r.RoomNumber, CheckInDate, CheckOutDate
        FROM Transactions t
        LEFT JOIN Rooms r ON t.RoomID = r.RoomID
        WHERE StudentID=?
    """, (student_id,))
    rows = cursor.fetchall()
    conn.close()
    headers = ["TransactionID", "StudentName", "RoomNumber", "CheckInDate", "CheckOutDate"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


def view_my_payments(student_id):
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Payments WHERE StudentID=?", (student_id,))
    rows = cursor.fetchall()
    conn.close()
    headers = ["PaymentID", "StudentID", "Amount", "PaymentDate", "PaymentStatus"]
    print(tabulate(rows, headers, tablefmt="double_grid"))


# ------------------------------
# Admin Menu
# ------------------------------
def admin_menu():
    while True:
        print("\nADMIN MENU")
        print(tabulate([
            ["1", "Add/View Rooms"],
            ["2", "Add/View/Delete Students"],
            ["3", "Add/View/Delete Staff"],
            ["4", "Manage Payments"],
            ["5", "View Transactions"],
            ["6", "Logout"]
        ], headers=["CHOICE", "ACTION"], tablefmt="grid"))

        choice = input("Enter choice (1-6): ")
        if choice == "1":
            sub_choice = input("1: Add Room, 2: View Rooms: ")
            if sub_choice == "1":
                add_room()
            elif sub_choice == "2":
                view_rooms()
        elif choice == "2":
            sub_choice = input("1: Add Student, 2: View Students, 3: Delete Student: ")
            if sub_choice == "1":
                add_student()
            elif sub_choice == "2":
                view_students()
            elif sub_choice == "3":
                delete_student()
        elif choice == "3":
            sub_choice = input("1: Add Staff, 2: View Staff, 3: Delete Staff: ")
            if sub_choice == "1":
                add_staff()
            elif sub_choice == "2":
                view_staff()
            elif sub_choice == "3":
                delete_staff()
        elif choice == "4":
            sub_choice = input("1: View Payments, 2: Add Payment, 3: Update Payment: ")
            if sub_choice == "1":
                view_payments()
            elif sub_choice == "2":
                add_payment()
            elif sub_choice == "3":
                update_payment()
        elif choice == "5":
            view_transactions()
        elif choice == "6":
            print("Logging out...")
            break
        else:
            print("Invalid choice!")


# ------------------------------
# Student Menu
# ------------------------------
def student_menu(student_id):
    while True:
        print("\nSTUDENT MENU")
        print(tabulate([
            ["1", "View Available Rooms"],
            ["2", "Request Room"],
            ["3", "Vacate Room"],
            ["4", "View My Transactions"],
            ["5", "View My Payments"],
            ["6", "Logout"]
        ], headers=["CHOICE", "ACTION"], tablefmt="grid"))

        choice = input("Enter choice (1-6): ")
        if choice == "1":
            view_rooms()
        elif choice == "2":
            request_room(student_id)
        elif choice == "3":
            vacate_room(student_id)
        elif choice == "4":
            view_my_transactions(student_id)
        elif choice == "5":
            view_my_payments(student_id)
        elif choice == "6":
            print("Logging out...")
            break
        else:
            print("Invalid choice!")


# ------------------------------
# Login
# ------------------------------
def login():
    print("\n===== LOGIN =====")
    role = input("Login as (admin/student): ").strip().lower()

    if role == "admin":
        username = input("Enter username: ")
        password = input("Enter password: ")
        if username == "admin" and password == "admin123":
            print(" Login successful! Welcome Admin.")
            admin_menu()
        else:
            print(" Invalid admin credentials!")

    elif role == "student":
        try:
            student_id = int(input("Enter your StudentID: "))
        except ValueError:
            print(" Invalid input. StudentID must be a number.")
            return

        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("SELECT Name FROM Students WHERE StudentID=?", (student_id,))
        student = cursor.fetchone()
        conn.close()

        if student:
            print(f" Login successful! Welcome {student[0]}.")
            student_menu(student_id)
        else:
            print(" Error: Student not found. Please contact the admin.")

    else:
        print(" Invalid choice. Please enter 'admin' or 'student'.")


# ------------------------------
# Run
# ------------------------------
if __name__ == "__main__":
    create_db()  # Ensure DB & tables exist
    login()
