from django.contrib import admin
from .models import Assessment, AssessmentProblem

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "created_by",
        "start_time",
        "deadline",
        "status",
    )

    list_filter = ("status",)
    search_fields = ("title", "description")

@admin.register(AssessmentProblem)
class AssessmentProblemAdmin(admin.ModelAdmin):
    list_display = ("assessment", "problem", "marks", "order")
    list_filter = ("assessment",)
    search_fields = ("assessment__title", "problem__title")