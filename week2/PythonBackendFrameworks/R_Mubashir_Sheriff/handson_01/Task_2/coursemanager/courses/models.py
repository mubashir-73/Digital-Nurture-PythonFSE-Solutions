from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=100)
    head_of_dept = models.CharField(max_length=100)
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(unique=True, max_length=10)
    credits = models.IntegerField()
    department = models.ForeignKey(Department,on_delete= models.CASCADE, related_name='courses')
    def __str__(self):
        return f"{self.name} ({self.code})"

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='students')
    enrollment_year = models.IntegerField()
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateField()
    grade = models.CharField(null=True, blank=True)
    def __str__(self):
        return f"{self.student} enrolled in {self.course} on {self.enrollment_date}"
    class Meta:
        unique_together = ('student', 'course')  # Done this as per step 15 of task 1.
