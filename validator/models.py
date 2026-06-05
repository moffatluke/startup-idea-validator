from django.db import models


class Analysis(models.Model):
    idea_name = models.CharField(max_length=100)
    description = models.TextField()
    target_market = models.CharField(max_length=200)
    problem = models.CharField(max_length=200)
    ai_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # default ordering for queries + fix the admin's "Analysiss" label
        ordering = ['-created_at']
        verbose_name_plural = "Analyses"

    def __str__(self):
        return self.idea_name
