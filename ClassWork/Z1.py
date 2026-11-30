import sqlite3

conn=sqlite3.connect("student-jurnal.db")
cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT ,
    age INTEGER,
    major TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    instructor TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses_students (
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY (student_id) REFERENCES  students(id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")

conn.commit()

while True:
    print("\n1. Додати нового студента")
    print("2. Показати список студентів")
    print("3. Додати новий курс")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    if choice == "1":
        name = input("Ім'я: ")
        age = int(input("Вік: "))
        major = input("Спеціальність: ")
        cursor.execute(
            "INSERT INTO students (name, age, major) VALUES (?, ?, ?)",
            (name, age, major)
        )
        conn.commit()
        print("Студента додано успішно!")
    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        for student in cursor.fetchall():
            print(student)
    elif choice == "3":
        course_name = input("Ім'я курсу: ")
        instructor = input("Ім'я інструктора: ")
        cursor.execute(
            "INSERT INTO courses (course_name, instructor) VALUES (?, ?)",
            (course_name, instructor)
        )
        conn.commit()
        print("Курс успішно додано!")
    elif choice == "4":
        cursor.execute("SELECT * FROM courses")
        for course in cursor.fetchall():
            print(course)
    elif choice == "5":
        student_id = int(input("ІД студента: "))
        course_id = int(input("ІД курсу: "))
        cursor.execute(
            "INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)",
            (student_id, course_id)
        )
        conn.commit()
        print("Студента успішно зареєстровано на курс!")
    elif choice == "6":
        course_id = input("Введіть конкретний курс: ")
        cursor.execute(
            """
            SELECT students.id, students.name, students.major
            FROM students
                JOIN student_courses ON
                students.id = student_courses.student_id
            WHERE student_courses.course_id = ?
            """,
            (course_id, )
        )
        for student in cursor.fetchall():
            print(student)
    elif choice == "7":
        break
    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")