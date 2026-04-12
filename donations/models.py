from django.db import models
from django.contrib.auth.models import User

class Donation(models.Model):
    STATUS_CHOICES = (
        ('Available', 'Available'),
        ('Claimed', 'Claimed'),
    )

    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    title = models.CharField(max_length=200)
    description = models.TextField()
    quantity = models.CharField(max_length=100)
    pickup_location = models.CharField(max_length=255)
    image = models.ImageField(upload_to='donation_images/', blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Available')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.status}"
