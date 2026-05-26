from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название курса")
    price = models.IntegerField(verbose_name="Стоимость")

    def __str__(self):
        return self.title

#-------------------------------------------------------------------------------------------Практическая 30
class PremiumCourse(Course):
    mentor_name = models.CharField(max_length=150, verbose_name="Имя ментора")
    max_students = models.PositiveIntegerField(
        default=20,
        verbose_name="Макс. количество студентов"
    )
    has_certificate = models.BooleanField(
        default=True,
        verbose_name="Выдаётся сертификат"
    )

    class Meta:
        verbose_name = "Премиум-курс"
        verbose_name_plural = "Премиум-курсы"

    def __str__(self):
        return f"[Premium] {self.title}"
#----------------------------------------------------------------------------------------------


class Student(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя студенты")
    courses = models.ManyToManyField(Course, through='Enrollment', verbose_name="Курсы")

    def __str__(self):
        return self.name

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    date_enrolled = models.DateField(auto_now_add=True, verbose_name="Дата записи")
    is_completed = models.BooleanField(default=False, verbose_name="Курс пройден")

    def __str__(self):
        return f"{self.student.name} записан на {self.course.title}"