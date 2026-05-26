from django.contrib import admin
from .models import Course, PremiumCourse, Student, Enrollment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price')

@admin.register(PremiumCourse)
class PremiumCourseAdmin(admin.ModelAdmin):
    # PremiumCourse наследует title и price от Course
    list_display = ('id', 'title', 'price', 'mentor_name', 'max_students', 'has_certificate')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'date_enrolled', 'is_completed')
