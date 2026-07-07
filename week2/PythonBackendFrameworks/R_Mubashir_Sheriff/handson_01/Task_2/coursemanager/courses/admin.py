from django.contrib import admin

from courses.models import Course, Department, Enrollment, Student

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name','code','credits','department']
    search_fields = ['name','code']
    list_filter = ['department']

# Register your models here.
admin.site.register(Department)
admin.site.register(Student)
admin.site.register(Enrollment)