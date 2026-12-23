from django.db import models


class AIReview(models.Model):

    class Verdict(models.TextChoices):
        APPROVED = "APPROVED", "Approved"
        FLAGGED = "FLAGGED", "Flagged"
        NEEDS_REVIEW = "NEEDS_REVIEW", "Needs Review"

    submission = models.OneToOneField(
        "submissions.Submission",
        on_delete=models.CASCADE,
        related_name="ai_review"
    )

    verdict = models.CharField(
        max_length=20,
        choices=Verdict.choices,
        default=Verdict.NEEDS_REVIEW
    )

    correctness_score = models.FloatField(null=True, blank=True)
    code_quality_score = models.FloatField(null=True, blank=True)

    hardcoding_detected = models.BooleanField(default=False)

    feedback = models.TextField(blank=True)
    detailed_analysis = models.TextField(blank=True)

    model_name = models.CharField(max_length=100, blank=True)

    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AI Review - Submission {self.submission_id}"