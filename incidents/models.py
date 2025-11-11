from django.db import models


class Incident(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]

    SOURCE_CHOICES = [
        ('operator', 'Operator'),
        ('monitoring', 'Monitoring'),
        ('partner', 'Partner'),
    ]

    description = models.TextField(
        max_length=200,
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
    )
    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return f"Incident {self.id} - {self.status}"
