from django.contrib import admin
from .models import AIReview


@admin.register(AIReview)
class AIReviewAdmin(admin.ModelAdmin):
    list_display = (
        "submission",
        "verdict",
        "correctness_score",
        "code_quality_score",
        "hardcoding_detected",
        "reviewed_at",
    )

    list_filter = ("verdict", "hardcoding_detected")
    search_fields = ("submission__student__username",)
    readonly_fields = ("reviewed_at",)