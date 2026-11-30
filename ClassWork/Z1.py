import sqlite3

conn=sqlite3.connect("student-jurnal.db")
cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students{
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT ,
    age INTEGER,
    major TEXT
}
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses {
    course_id INT PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    instructor TEXT
}
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses {
    student_id INTEGER
    course_id INTEGER
    FOREIGN KEY (students_id) REFERENCES students(id)
    FOREIGN KEY (course_id) REFERENCES courses(id)
}
""")

conn.commit()

while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    if choice == "1":
        pass
    elif choice == "2":
        pass
    elif choice == "3":
        pass
    elif choice == "4":
        pass
    elif choice == "5":
        pass
    elif choice == "6":
        pass
    elif choice == "7":
        break
    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")