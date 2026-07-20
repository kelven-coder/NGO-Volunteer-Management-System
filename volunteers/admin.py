from django.contrib import admin
from .models import Volunteer, Opportunity, Application, Shift, Training, ImpactReport


@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone', 'city', 'is_active', 'created_at']
    list_filter = ['gender', 'availability', 'is_active', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone', 'city']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Personal Information', {
            'fields': ('user', 'first_name', 'last_name', 'email', 'phone', 'date_of_birth', 'gender')
        }),
        ('Address', {
            'fields': ()
        }),
        ('Volunteer Details', {
            'fields': ('skills', 'availability', 'hours_available', 'motivation')
        }),
        ('Emergency Contact', {
            'fields': ('emergency_contact_name', 'emergency_contact_phone')
        }),
        ('Additional', {
            'fields': ('profile_picture', 'is_active', 'created_at', 'updated_at')
        }),
    )


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'location', 'start_date', 'end_date', 'volunteers_needed', 'status']
    list_filter = ['category', 'status', 'start_date']
    search_fields = ['title', 'description', 'location']
    readonly_fields = ['created_at', 'updated_at', 'applications_count']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'category')
        }),
        ('Details', {
            'fields': ('required_skills', 'location', 'time_commitment', 'volunteers_needed')
        }),
        ('Schedule', {
            'fields': ('start_date', 'end_date')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'applications_count'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['volunteer', 'opportunity', 'status', 'applied_at']
    list_filter = ['status', 'applied_at']
    search_fields = ['volunteer__first_name', 'volunteer__last_name', 'opportunity__title']
    readonly_fields = ['applied_at', 'updated_at']


@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ['application', 'date', 'start_time', 'end_time', 'location', 'status']
    list_filter = ['status', 'date']
    search_fields = ['application__volunteer__first_name', 'application__volunteer__last_name', 'location']
    readonly_fields = ['created_at', 'duration']


@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'start_time', 'end_time', 'location', 'capacity', 'spots_remaining']
    list_filter = ['date']
    search_fields = ['title', 'description', 'location']
    filter_horizontal = ['enrolled_volunteers']


@admin.register(ImpactReport)
class ImpactReportAdmin(admin.ModelAdmin):
    list_display = ['volunteer', 'opportunity', 'hours_logged', 'date', 'beneficiaries_reached']
    list_filter = ['date']
    search_fields = ['volunteer__first_name', 'volunteer__last_name', 'opportunity__title', 'description']
    readonly_fields = ['created_at']
