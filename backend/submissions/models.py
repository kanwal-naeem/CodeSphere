from django.conf import settings
from django.db import models


class Submission(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        RUNNING = "RUNNING", "Running"
        ACCEPTED = "ACCEPTED", "Accepted"
        WRONG_ANSWER = "WRONG_ANSWER", "Wrong Answer"
        RUNTIME_ERROR = "RUNTIME_ERROR", "Runtime Error"
        TIME_LIMIT = "TIME_LIMIT", "Time Limit Exceeded"
        COMPILE_ERROR = "COMPILE_ERROR", "Compilation Error"
        FAILED = "FAILED", "Failed"

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="submissions"
    )

    problem = models.ForeignKey(
        "problems.Problem",
        on_delete=models.PROTECT,
        related_name="submissions"
    )

    assessment = models.ForeignKey(
        "assessments.Assessment",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="submissions"
    )

    source_code = models.TextField()

    programming_language = models.CharField(max_length=30)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    score = models.PositiveIntegerField(default=0)

    execution_time = models.FloatField(null=True, blank=True)
    memory_used = models.PositiveIntegerField(null=True, blank=True)

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.problem.title}"

class TestResult(models.Model):

    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name="test_results"
    )

    test_case = models.ForeignKey(
        "problems.TestCase",
        on_delete=models.PROTECT,
        related_name="test_results"
    )

    actual_output = models.TextField(blank=True)

    is_passed = models.BooleanField(default=False)

    execution_time = models.FloatField(null=True, blank=True)
    memory_used = models.PositiveIntegerField(null=True, blank=True)

    error_message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        result = "Passed" if self.is_passed else "Failed"
        return f"Submission {self.submission_id} - {result}"

class TeacherReview(models.Model):

    class Decision(models.TextChoices):
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        REVISION_REQUIRED = "REVISION_REQUIRED", "Revision Required"

    submission = models.OneToOneField(
        Submission,
        on_delete=models.CASCADE,
        related_name="teacher_review"
    )

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="teacher_reviews"
    )

    decision = models.CharField(
        max_length=20,
        choices=Decision.choices
    )

    marks_awarded = models.PositiveIntegerField(default=0)

    feedback = models.TextField(blank=True)

    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Teacher Review - Submission {self.submission_id}"