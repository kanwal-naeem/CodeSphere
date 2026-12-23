
from django.conf import settings
from django.db import models


class Assessment(models.Model):

    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        PUBLISHED = "PUBLISHED", "Published"
        CLOSED = "CLOSED", "Closed"

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_assessments"
    )

    start_time = models.DateTimeField()
    deadline = models.DateTimeField()

    duration_minutes = models.PositiveIntegerField(
        default=60
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class AssessmentProblem(models.Model):

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="assessment_problems"
    )

    problem = models.ForeignKey(
        "problems.Problem",
        on_delete=models.PROTECT,
        related_name="assessment_problems"
    )

    marks = models.PositiveIntegerField(default=100)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]
        constraints = [
            models.UniqueConstraint(
                fields=["assessment", "problem"],
                name="unique_problem_per_assessment"
            )
        ]

    def __str__(self):
        return f"{self.assessment.title} - {self.problem.title}"