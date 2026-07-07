"""
shell_queries.py
Just a record of what I ran in `python manage.py shell` for Task 2.
This is not a script paste one at a time.
"""

from courses.models import Department, Course, Student, Enrollment
from django.db.models import Count, F

# create sample data
cs = Department.objects.create(name="Computer Science", budget=850000)
ec = Department.objects.create(name="Electronics", budget=620000)

Course.objects.create(name="Data Structures", code="CS101", credits=4, department=cs)
Course.objects.create(name="DBMS", code="CS102", credits=3, department=cs)
Course.objects.create(name="OOP", code="CS103", credits=4, department=cs)
Course.objects.create(name="Circuit Theory", code="EC101", credits=3, department=ec)

Student.objects.create(first_name="Arjun", last_name="Mehta", email="arjun@college.edu",
                        department=cs, enrollment_year=2022)
Student.objects.create(first_name="Priya", last_name="Suresh", email="priya@college.edu",
                        department=cs, enrollment_year=2022)
Student.objects.create(first_name="Rohan", last_name="Verma", email="rohan@college.edu",
                        department=ec, enrollment_year=2021)
Student.objects.create(first_name="Sneha", last_name="Patel", email="sneha@college.edu",
                        department=cs, enrollment_year=2023)
Student.objects.create(first_name="Vikram", last_name="Das", email="vikram@college.edu",
                        department=ec, enrollment_year=2022)

# step 17 - courses in CS department
Course.objects.filter(department__name="Computer Science")

# step 18 - course count per department
Department.objects.annotate(course_count=Count("courses"))

# step 19 - select_related to avoid N+1
students_with_dept = Student.objects.select_related("department").all()
for s in students_with_dept:
    print(s.first_name, s.department.name)
# check connection.queries length here - should be just 1 query
# Output:
#Arjun Computer Science
#Priya Computer Science
#Rohan Electronics
#Sneha Computer Science
#Vikram Electronics

# step 20 - bump budgets by 10% without pulling rows into python
Department.objects.update(budget=F("budget") * 1.1) #2

# TASK 3
# I have used admin, admin@college.edu and admin@123