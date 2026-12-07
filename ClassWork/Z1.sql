CREATE TABLE IF NOT EXISTS students{
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT ,
    age INTEGER,
    major TEXT
}

CREATE TABLE IF NOT EXISTS courses {
    course_id INT PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    instructor TEXT
}

CREATE TABLE IF NOT EXISTS courses {
    student_id INTEGER
    course_id INTEGER
    FOREIGN KEY (students_id) REFERENCES students(id)
    FOREIGN KEY (course_id) REFERENCES courses(id)
}