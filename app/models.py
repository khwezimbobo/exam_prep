from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Organization(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return (f"ID: {self.id}, name: {self.name}")

class User(AbstractUser):
    organizaton = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name='users')

    def __str__(self):
        return (f"ID: {self.id}, username: {self.username}")

class berth(models.Model):
    STATUES =[('SCHEDULED', 'scheduled'),('DOCKED','docked'),('CLEARED', 'cleared')]
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name='berths')
    manifest_ref = models.CharField(max_length=200, unique=True)
    vessel_name = models.CharField(max_length=200)
    terminal_berth = models.CharField(max_length=200)
    booking_status = models.CharField(choices=STATUES, max_length=200)
    cargo_tonnade = models.DecimalField(max_digits=7, decimal_places=2)
    berth_utilization_pct = models.DecimalField(max_digits=5, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.manifest_ref
