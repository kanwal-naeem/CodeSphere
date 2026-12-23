
from django.conf import settings
from django.db import models


class Problem(models.Model):

    class Difficulty(models.TextChoices):
        EASY = "EASY", "Easy"
        MEDIUM = "MEDIUM", "Medium"
        HARD = "HARD", "Hard"

    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        PUBLISHED = "PUBLISHED", "Published"
        ARCHIVED = "ARCHIVED", "Archived"

    title = models.CharField(max_length=200)
    description = models.TextField()

    difficulty = models.CharField(
        max_length=10,
        choices=Difficulty.choices,
        default=Difficulty.EASY
    )

    input_format = models.TextField()
    output_format = models.TextField()
    constraints = models.TextField(blank=True)

    time_limit = models.PositiveIntegerField(default=2)
    memory_limit = models.PositiveIntegerField(default=256)

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_problems"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class TestCase(models.Model):

    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name="test_cases"
    )

    input_data = models.TextField()
    expected_output = models.TextField()

    is_hidden = models.BooleanField(default=False)

    points = models.PositiveIntegerField(default=1)
    order = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order"]
        constraints = [
            models.UniqueConstraint(
                fields=["problem", "order"],
                name="unique_testcase_order_per_problem"
            )
        ]

    def __str__(self):
        visibility = "Hidden" if self.is_hidden else "Public"
        return f"{self.problem.title} - Test {self.order} ({visibility})"
