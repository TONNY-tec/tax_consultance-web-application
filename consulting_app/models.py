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
    terms_accepted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_handled = models.BooleanField(default=False)
    handled_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.full_name} - {self.service}"


# admin

class Career(models.Model):
    title = models.CharField(max_length=200)
    department = models.CharField(max_length=100, default="Tax Advisory")
    location = models.CharField(max_length=100, default="Westlands, Nairobi")
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    posted_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Resource(models.Model):
    CATEGORY_CHOICES = [
        ('KRA_GUIDE', 'KRA Guides'),
        ('TAX_CALENDAR', 'Tax Calendars'),
        ('COMPLIANCE', 'Compliance Checklists'),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    file_upload = models.FileField(upload_to='resources/')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title