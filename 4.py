# ERP STUDENT COURSE REGISTRATION SYSTEM

import pandas as pd
import numpy as np

# ------------------ Student Information ------------------
students = {}

def add_student():
    sid = input("Enter Student ID: ")
    if sid in students:
        print("⚠ Student already exists")
        return
    students[sid] = {
        "Name": input("Enter Name: "),
        "Phone": input("Enter Phone Number: "),
        "Email": input("Enter Email: ")
    }
    print("✅ Student registered successfully")

def student_exists(sid):
    return sid in students

def view_students():
    if not students:
        print("No student records available")
        return
    df = pd.DataFrame.from_dict(students, orient='index')
    print("\nStudent Information Table")
    print(df)

# ------------------ Course Registration ------------------
courses = {
    "C101": "Python",
    "C102": "DSA",
    "C103": "DBMS",
    "C104": "OS",
    "C105": "CN",
    "C106": "SE",
    "C107": "Web Tech",
    "C108": "AI",
    "C109": "ML",
    "C110": "Cloud"
}

registrations = {}

def register_courses():
    sid = input("Enter Student ID: ")
    if not student_exists(sid):
        print("❌ Student not registered. Please register student first.")
        return

    print("\nAvailable Courses:")
    for cid, cname in courses.items():
        print(cid, "-", cname)

    selected = input("\nEnter course IDs (comma separated): ").split(",")

    if sid not in registrations:
        registrations[sid] = []

    for cid in selected:
        cid = cid.strip()
        if cid in courses and courses[cid] not in registrations[sid]:
            registrations[sid].append(courses[cid])

    print("✅ Courses registered successfully")

def view_registered_courses(sid):
    return registrations.get(sid, [])

# ------------------ Time Table ------------------
time_slots = {
    "Python": "Mon 9-11",
    "DSA": "Mon 11-1",
    "DBMS": "Tue 9-11",
    "OS": "Tue 11-1",
    "CN": "Wed 9-11",
    "SE": "Wed 11-1",
    "Web Tech": "Thu 9-11",
    "AI": "Thu 11-1",
    "ML": "Fri 9-11",
    "Cloud": "Fri 11-1"
}

def show_timetable():
    sid = input("Enter Student ID: ")
    if not student_exists(sid):
        print("❌ Invalid Student ID")
        return

    courses_list = view_registered_courses(sid)
    if not courses_list:
        print("❌ No registered courses found")
        return

    print("\n📅 Course Timetable")

    timetable_array = np.array(
        [[course, time_slots.get(course, "TBA")] for course in courses_list]
    )

    for row in timetable_array:
        print(row[0], "->", row[1])

# ------------------ Main Program ------------------
while True:
    print("\n===== ERP STUDENT COURSE REGISTRATION SYSTEM =====")
    print("1. Student Information Module")
    print("2. Course Registration Module")
    print("3. Course Timetable Module")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("1. Register Student")
        print("2. View Students")
        sub = input("Choose: ")

        if sub == "1":
            add_student()
        elif sub == "2":
            view_students()

    elif choice == "2":
        register_courses()

    elif choice == "3":
        show_timetable()

    elif choice == "4":
        print("✅ Exiting system")
        break

    else:
        print("❌ Invalid choice")