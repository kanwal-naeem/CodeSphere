from django.contrib import admin
from .models import Submission, TestResult, TeacherReview


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "problem",
        "programming_language",
        "status",
        "score",
        "submitted_at",
    )

    list_filter = ("status", "programming_language")
    search_fields = ("student__username", "problem__title")
    readonly_fields = ("submitted_at",)

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = (
        "submission",
        "test_case",
        "is_passed",
        "execution_time",
        "created_at",
    )

    list_filter = ("is_passed",)
    search_fields = ("submission__student__username",)
    readonly_fields = ("created_at",)

@admin.register(TeacherReview)
class TeacherReviewAdmin(admin.ModelAdmin):
    list_display = (
        "submission",
        "teacher",
        "decision",
        "marks_awarded",
        "reviewed_at",
    )

    list_filter = ("decision",)
    search_fields = (
        "submission__student__username",
        "teacher__username",
    )
    readonly_fields = ("reviewed_at",)