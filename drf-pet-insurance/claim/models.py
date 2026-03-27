import hashlib
from django.db import models
from django.conf import settings
from pet.models import Pet


class Claim(models.Model):
    STATUS_CHOICES = (
        ('PROCESSING', 'Processing'),
        ('IN_REVIEW', 'In Review'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE)
    invoice = models.FileField(upload_to='invoices/', null=True, blank=True)
    invoice_hash = models.CharField(max_length=64, unique=True, null=True, blank=True)
    invoice_date = models.DateField()
    date_of_event = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PROCESSING')
    review_notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def generate_invoice_hash(self):
        if not self.invoice:
            return None
    
        file_content = self.invoice.read()
        file_hash = hashlib.sha256(file_content).hexdigest()
        self.invoice.seek(0)
        return file_hash
    
    
    def save(self, *args, **kwargs):
        if self.invoice and not self.invoice_hash:
            self.invoice_hash = self.generate_invoice_hash()
    
        super().save(*args, **kwargs)