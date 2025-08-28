from django.contrib import admin
from .models import Department, Course, Student, Enrollment

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name",)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "department", "credits")
    list_filter = ("department",)
    search_fields = ("code", "title")

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_no", "first_name", "last_name", "email", "department")
    search_fields = ("roll_no", "first_name", "last_name", "email")
    list_filter = ("department",)

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "semester", "year", "grade")
    list_filter = ("semester", "year", "course__department")
    search_fields = ("student__roll_no", "course__code")
