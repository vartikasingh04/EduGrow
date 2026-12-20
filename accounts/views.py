
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .forms import StudentRegistrationForm

from .models import (
    UserProfile,
    Course,
    Enrollment,
    Attendance,
    Quiz,
    Question,
    QuizAttempt,
    StudyMaterial,
    Notice
)


# ==============================
# STUDENT REGISTRATION
# ==============================

def register(request):

    if request.user.is_authenticated:
        return redirect('student_dashboard')

    if request.method == 'POST':

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            messages.success(
                request,
                'Registration successful! Please login.'
            )

            return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


# ==============================
# USER LOGIN
# ==============================

def user_login(request):

    if request.user.is_authenticated:

        if request.user.is_superuser or request.user.is_staff:
            return redirect('/admin/')

        return redirect('student_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # Normal student login
            if not user.is_superuser and not user.is_staff:
                return redirect('student_dashboard')

            # Admin login
            return redirect('/admin/')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'accounts/login.html')



# ==============================
# USER LOGOUT
# ==============================

@login_required
@require_POST
def user_logout(request):

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('login')


# ==============================
# STUDENT DASHBOARD
# ==============================

@login_required
def student_dashboard(request):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    profile, created = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'student'}
    )

    # Active enrolled courses
    enrollments = Enrollment.objects.filter(
        student=request.user,
        status='active'
    ).select_related('course')

    # Attendance records
    attendance_records = Attendance.objects.filter(
        student=request.user
    ).select_related('course')

    # Attendance statistics
    total_classes = attendance_records.count()

    present_classes = attendance_records.filter(
        status='present'
    ).count()

    absent_classes = attendance_records.filter(
        status='absent'
    ).count()

    late_classes = attendance_records.filter(
        status='late'
    ).count()

    # Present + Late count as attended
    attended_classes = present_classes + late_classes

    attendance_percentage = (
        round((attended_classes / total_classes) * 100)
        if total_classes > 0 else 0
    )

    return render(request, 'accounts/dashboard.html', {
        'profile': profile,
        'enrollments': enrollments,
        'total_courses': enrollments.count(),

        'attendance_records': attendance_records,
        'total_classes': total_classes,
        'present_classes': present_classes,
        'absent_classes': absent_classes,
        'late_classes': late_classes,
        'attendance_percentage': attendance_percentage,
    })


# ==============================
# ONLINE QUIZ LIST
# ==============================

@login_required
def quiz_list(request):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    # Get student's active enrolled courses
    enrolled_courses = Enrollment.objects.filter(
        student=request.user,
        status='active'
    ).values_list('course_id', flat=True)

    # Show active quizzes from enrolled courses
    quizzes = Quiz.objects.filter(
        course_id__in=enrolled_courses,
        is_active=True
    ).select_related('course')

    return render(request, 'accounts/quiz_list.html', {
        'quizzes': quizzes
    })


# ==============================
# TAKE QUIZ
# ==============================

@login_required
def take_quiz(request, quiz_id):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    # Check quiz and active enrollment
    quiz = get_object_or_404(
        Quiz,
        id=quiz_id,
        is_active=True,
        course__enrollments__student=request.user,
        course__enrollments__status='active'
    )

    questions = quiz.questions.all()

    if request.method == 'POST':

        score = 0

        # Check submitted answers
        for question in questions:

            selected_option = request.POST.get(
                f'question_{question.id}'
            )

            if selected_option == question.correct_option:
                score += question.marks

        # Calculate total marks
        total_marks = sum(
            question.marks for question in questions
        )

        # Calculate percentage
        percentage = (
            round((score / total_marks) * 100)
            if total_marks > 0 else 0
        )

        # Save quiz attempt
        QuizAttempt.objects.create(
            student=request.user,
            quiz=quiz,
            score=score
        )

        # Show result
        return render(request, 'accounts/quiz_result.html', {
            'quiz': quiz,
            'score': score,
            'total_marks': total_marks,
            'percentage': percentage,
        })

    # Display quiz questions
    return render(request, 'accounts/take_quiz.html', {
        'quiz': quiz,
        'questions': questions
    })

# ==============================
# STUDY MATERIALS
# ==============================

@login_required
def study_materials(request):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    enrolled_courses = Enrollment.objects.filter(
        student=request.user,
        status='active'
    ).values_list('course_id', flat=True)

    materials = StudyMaterial.objects.filter(
        course_id__in=enrolled_courses
    ).select_related('course').order_by('-uploaded_at')

    return render(request, 'accounts/study_materials.html', {
        'materials': materials
    })


# ==============================
# STUDENT NOTICES
# ==============================

@login_required
def notice_list(request):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    notices = Notice.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(request, 'accounts/notices.html', {
        'notices': notices
    })
