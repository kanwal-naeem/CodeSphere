from django.contrib import admin
from .models import Problem, TestCase


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "difficulty",
        "status",
        "created_by",
        "created_at",
    )

    list_filter = ("difficulty", "status")
    search_fields = ("title", "description")

   


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = (
        "problem",
        "order",
        "is_hidden",
        "points",
    )

    list_filter = ("is_hidden",)
    search_fields = ("problem__title",)