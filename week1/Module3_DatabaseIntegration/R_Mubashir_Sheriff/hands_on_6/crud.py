"""
Hands-On 6

Without joinedload:
13 SQL Queries

With joinedload:
1 SQL Query

joinedload removes the N+1 problem.
"""

from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, joinedload

from models import (
    Department,
    Student,
    Course,
    Enrollment
)

engine = create_engine(
    "postgresql+psycopg2://postgres:password@localhost/college_db_orm",
    echo=True
)

Session = sessionmaker(bind=engine)
session = Session()

# ----------------------------------------------------
# 81. Insert Departments
# ----------------------------------------------------

d1 = Department(dept_name="Computer Science", head_of_dept="Dr Kumar", budget=800000)
d2 = Department(dept_name="Electronics", head_of_dept="Dr Nair", budget=600000)
d3 = Department(dept_name="Mechanical", head_of_dept="Dr Iyer", budget=500000)

session.add_all([d1, d2, d3])
session.commit()

# ----------------------------------------------------
# 81. Insert Students
# ----------------------------------------------------

students = [
    Student(first_name="Arjun", last_name="Mehta", email="a@gmail.com", date_of_birth=date(2003,1,1), enrollment_year=2022, department=d1),
    Student(first_name="Priya", last_name="Suresh", email="b@gmail.com", date_of_birth=date(2003,2,2), enrollment_year=2022, department=d1),
    Student(first_name="Rohan", last_name="Verma", email="c@gmail.com", date_of_birth=date(2002,3,3), enrollment_year=2021, department=d2),
    Student(first_name="Sneha", last_name="Patel", email="d@gmail.com", date_of_birth=date(2004,4,4), enrollment_year=2023, department=d3),
    Student(first_name="Vikram", last_name="Das", email="e@gmail.com", date_of_birth=date(2003,5,5), enrollment_year=2022, department=d1)
]

session.add_all(students)
session.commit()

# ----------------------------------------------------
# 82. Insert Courses
# ----------------------------------------------------

c1 = Course(course_name="DBMS", course_code="CS102", credits=3, department=d1)
c2 = Course(course_name="DSA", course_code="CS101", credits=4, department=d1)
c3 = Course(course_name="Circuit Theory", course_code="EC101", credits=3, department=d2)

session.add_all([c1, c2, c3])
session.commit()

# ----------------------------------------------------
# Insert Enrollments
# ----------------------------------------------------

e1 = Enrollment(student=students[0], course=c1, enrollment_date=date.today(), grade="A")
e2 = Enrollment(student=students[1], course=c1, enrollment_date=date.today(), grade="B")
e3 = Enrollment(student=students[2], course=c3, enrollment_date=date.today(), grade="A")
e4 = Enrollment(student=students[3], course=c2, enrollment_date=date.today(), grade="A")

session.add_all([e1, e2, e3, e4])
session.commit()

# ----------------------------------------------------
# 83. Read Students
# ----------------------------------------------------

result = session.query(Student)\
    .join(Department)\
    .filter(Department.dept_name == "Computer Science")\
    .all()

print("\nComputer Science Students")

for student in result:
    print(student.first_name, student.last_name)

# ----------------------------------------------------
# 84. Read Enrollments
# ----------------------------------------------------

print("\nEnrollments")

enrollments = session.query(Enrollment).all()

for e in enrollments:
    print(e.student.first_name, "-", e.course.course_name)

# ----------------------------------------------------
# 85. Update Student
# ----------------------------------------------------

student = session.query(Student)\
    .filter(Student.email == "a@gmail.com")\
    .first()

student.enrollment_year = 2024

session.commit()

# ----------------------------------------------------
# 86. Delete Enrollment
# ----------------------------------------------------

enrollment = session.query(Enrollment).first()

session.delete(enrollment)

session.commit()

# ----------------------------------------------------
# 87 - 90 joinedload
# ----------------------------------------------------

print("\nUsing joinedload")

records = session.query(Enrollment)\
    .options(
        joinedload(Enrollment.student),
        joinedload(Enrollment.course)
    ).all()

for r in records:
    print(r.student.first_name, "-", r.course.course_name)

# ----------------------------------------------------
# 91 Bonus (Django)
# ----------------------------------------------------

# Enrollment.objects.select_related(
#     "student",
#     "course"
# ).all()

session.close()
