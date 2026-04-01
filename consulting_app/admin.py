from django.contrib import admin

# Register your models here.
from .models import Consultation, Career, Resource

# Branding the Admin Header
admin.site.site_header = "HS Consulting Management Suite"
admin.site.site_title = "HS Consulting Portal"
admin.site.index_title = "Firm Operations Dashboard"

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'service', 'urgency_status', 'created_at')
    list_filter = ('service', 'urgency', 'created_at')
    search_fields = ('full_name', 'email', 'company_name')
    readonly_fields = ('created_at',)
    
    def urgency_status(self, obj):
        # Professional color coding for urgency
        from django.utils.html import format_html
        colors = {'CRITICAL': 'red', 'URGENT': 'orange', 'NORMAL': 'green'}
        return format_html('<span style="color: {}; font-weight: bold;">{}</span>', 
                           colors.get(obj.urgency, 'black'), obj.get_urgency_display())

@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'is_active', 'posted_on')
    list_editable = ('is_active',) # Quick toggle from the list view
    search_fields = ('title', 'description')

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at')
    list_filter = ('category',)