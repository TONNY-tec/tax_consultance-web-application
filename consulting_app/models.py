from django.db import models

class Consultation(models.Model):
    SERVICE_CHOICES = [
        ('TAX_HEALTH', 'Tax Health Check'),
        ('ETIMS', 'eTIMS Implementation'),
        ('VAT_KRA', 'VAT & KRA Ledger Correction'),
        ('PAYE_WHT', 'PAYE & Withholding Tax'),
        ('ADVISORY', 'Strategic Tax Advisory'),
        ('AUDIT', 'KRA Audit & Appeals'),
    ]
    
    URGENCY_CHOICES = [
        ('NORMAL', 'Normal Query'),
        ('URGENT', 'Urgent (Upcoming Deadline)'),
        ('CRITICAL', 'Immediate (KRA Audit/Notice)'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    company_name = models.CharField(max_length=150, blank=True, null=True) # Optional
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='NORMAL')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.service}"