from django.db import models
from django.contrib.auth.models import User

class Asset(models.Model):
    CATEGORY_CHOICES = [
        ('Aircraft', '🛩️ Aircraft'),
        ('Ground Equipment', '🧰 Ground Equipment'),
        ('Training Tools', '📚 Training Tools'),
        ('IT Infrastructure', '💻 IT Infrastructure'),
    ]
    
    CONDITION_CHOICES = [
        ('New', 'New'),
        ('Good', 'Good'),
        ('Fair', 'Fair'),
        ('Poor', 'Poor'),
        ('Needs Repair', 'Needs Repair'),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    condition = models.CharField(max_length=50, choices=CONDITION_CHOICES, blank=True)
    location = models.CharField(max_length=200, blank=True)
    date = models.DateField(blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    needs_maintenance = models.BooleanField(default=False)
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assets')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.category})"

    class Meta:
        ordering = ['-created_at']
