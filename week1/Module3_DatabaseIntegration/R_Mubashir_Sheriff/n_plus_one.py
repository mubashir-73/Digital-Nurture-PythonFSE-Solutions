import psycopg2
import time

conn = psycopg2.connect(
    host="localhost",
    database="college_db",
    user="postgres",
    password="your_password"
)

cur = conn.cursor()

# ----------------------------------------------------
# Version 1 : N + 1 Problem
# ----------------------------------------------------

start = time.time()

query_count = 1

cur.execute("SELECT * FROM enrollments")
enrollments = cur.fetchall()

for row in enrollments:
    student_id = row[1]

    cur.execute(
        "SELECT first_name, last_name FROM students WHERE student_id=%s",
        (student_id,)
    )

    cur.fetchone()
    query_count += 1

end = time.time()

print("Version 1")
print("Queries Executed :", query_count)
print("Time :", end - start)

# ----------------------------------------------------
# Version 2 : JOIN
# ----------------------------------------------------

start = time.time()

cur.execute("""
SELECT e.enrollment_id,
       s.first_name,
       s.last_name,
       c.course_name
FROM enrollments e
JOIN students s
ON e.student_id = s.student_id
JOIN courses c
ON e.course_id = c.course_id;
""")

rows = cur.fetchall()

end = time.time()

print("\nVersion 2")
print("Queries Executed : 1")
print("Time :", end - start)

cur.close()
conn.close()

# ----------------------------------------------------
# Comments
#
# Version 1:
# 1 query fetches enrollments.
# N more queries fetch each student.
#
# Total = N + 1 queries.
#
# With 10,000 enrollments,
# total queries = 10,001.
#
# Version 2:
# Uses one JOIN query.
# Total queries = 1.
# ----------------------------------------------------
