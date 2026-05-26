from django.shortcuts import render
from django.db import transaction
from .models import Course, Student, Enrollment, PremiumCourse


def course_analytics_view(request):
    top_expensive_courses = Course.objects.filter(price__gt=5000).order_by('-price')[:3]
    cheapest_course = Course.objects.order_by('price').first()

    #Практическая 30
    premium_courses = PremiumCourse.objects.all().order_by('-price')

    context = {
        'courses': top_expensive_courses,
        'cheapest': cheapest_course,
        'premium_courses': premium_courses,
    }
    return render(request, 'core/analytics.html', context)

#Практическая 31
def enroll_student_view(request):
    """
    Демонстрация транзакции с намеренным откатом.
    Все три операции (создать студента, создать курс, записать на курс)
    выполняются внутри одного atomic-блока.
    Если любая из них падает — БД возвращается в исходное состояние.
    """
    result = None
    error = None

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'success':
            # ── Сценарий 1: всё проходит успешно ──────────────────────────
            try:
                with transaction.atomic():
                    student = Student.objects.create(name="Алия Сейткали")
                    course  = Course.objects.create(title="Django Pro", price=12000)
                    Enrollment.objects.create(student=student, course=course)
                    result = (
                        f"Успех! Студент «{student.name}» "
                        f"записан на курс «{course.title}»."
                    )
            except Exception as e:
                error = f"Неожиданная ошибка: {e}"

        elif action == 'rollback':
            # ── Сценарий 2: транзакция откатывается ───────────────────────
            student_id_before = Student.objects.count()
            course_id_before  = Course.objects.count()

            try:
                with transaction.atomic():
                    # Шаг 1 — создаём студента (пока всё ок)
                    student = Student.objects.create(name="Тест Откат")

                    # Шаг 2 — создаём курс (пока всё ок)
                    course = Course.objects.create(title="Курс-призрак", price=9999)

                    # Шаг 3 — намеренно вызываем ошибку
                    raise ValueError(
                        "Ошибка оплаты: недостаточно средств на счёте!"
                    )

                    # Эта строка никогда не выполнится
                    Enrollment.objects.create(student=student, course=course)

            except ValueError as e:
                student_id_after = Student.objects.count()
                course_id_after  = Course.objects.count()

                error = (
                    f"Транзакция отменена: {e}\n\n"
                    f"Студентов до: {student_id_before} → после: {student_id_after}\n"
                    f"Курсов до: {course_id_before} → после: {course_id_after}\n"
                    f"«Тест Откат» и «Курс-призрак» в БД не сохранились."
                )

    context = {
        'result': result,
        'error': error,
        'students': Student.objects.all(),
        'courses': Course.objects.all(),
    }
    return render(request, 'core/transaction_demo.html', context)