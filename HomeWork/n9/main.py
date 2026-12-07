import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

while True:
    print("\n1. Додати студента")
    print("2. Додати оцінку")
    print("3. Показати середній бал предметів для студентів молодше 20 років")
    print("4. Вихід")

    choice = input("Оберіть опцію: ")

    if choice == "1":
        name = input("Ім'я: ")
        age = int(input("Вік: "))

        cursor.execute(
            "INSERT INTO students (name, age) VALUES (?, ?)",
            (name, age)
        )
        conn.commit()

    elif choice == "2":
        student_id = int(input("ID студента: "))
        subject = input("Предмет: ")
        grade = int(input("Оцінка: "))

        cursor.execute(
            "INSERT INTO grades (student_id, subject, grade) VALUES (?, ?, ?)",
            (student_id, subject, grade)
        )
        conn.commit()

    elif choice == "3":
        cursor.execute("""
        SELECT grades.subject, AVG(grades.grade)
        FROM grades
        JOIN students
        ON grades.student_id = students.student_id
        WHERE students.age < 20
        GROUP BY grades.subject
        """)

        for row in cursor.fetchall():
            print(row)

    elif choice == "4":
        break

conn.close()