
from django.contrib import admin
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


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone', 'class_name')
    list_filter = ('role',)
    search_fields = ('user__username', 'phone')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'duration', 'fee', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status', 'enrolled_at')
    list_filter = ('status', 'course')
    search_fields = ('student__username', 'course__name')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'date', 'status')
    list_filter = ('status', 'course', 'date')
    search_fields = ('student__username', 'course__name')
    ordering = ('-date',)


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'total_marks', 'is_active')
    list_filter = ('is_active', 'course')
    search_fields = ('title', 'course__name')


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'quiz', 'correct_option', 'marks')
    list_filter = ('quiz',)
    search_fields = ('question_text',)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('student', 'quiz', 'score', 'attempted_at')
    list_filter = ('quiz', 'attempted_at')
    search_fields = ('student__username', 'quiz__title')
    readonly_fields = ('student', 'quiz', 'score', 'attempted_at')

@admin.register(StudyMaterial)
class StudyMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'uploaded_at')
    list_filter = ('course', 'uploaded_at')
    search_fields = ('title', 'description')

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('is_active',)