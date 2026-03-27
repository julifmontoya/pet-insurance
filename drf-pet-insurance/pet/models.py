from django.db import models
from django.conf import settings
from django.utils.timezone import now, localtime
from dateutil.relativedelta import relativedelta


class Pet(models.Model):
    SPECIES_CHOICES = (
        ('DOG', 'Dog'),
        ('CAT', 'Cat'),
        ('OTHER', 'Other'),
    )

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    species = models.CharField(max_length=10, choices=SPECIES_CHOICES)
    birth_date = models.DateField()
    coverage_start = models.DateField()
    coverage_end = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        today = localtime(now()).date()
    
        if not self.coverage_start:
            self.coverage_start = today
    
        if not self.coverage_end:
            self.coverage_end = self.coverage_start + relativedelta(years=1)
    
        super().save(*args, **kwargs)