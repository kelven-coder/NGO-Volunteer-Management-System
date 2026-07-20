from django.db import models
from django.contrib.auth.models import User
from django.core.validators import EmailValidator
import datetime


class Volunteer(models.Model):
    """Model representing a volunteer in the NGO system."""
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    AVAILABILITY_CHOICES = [
        ('WEEKDAY', 'Weekdays'),
        ('WEEKEND', 'Weekends'),
        ('FLEXIBLE', 'Flexible'),
        ('SPECIFIC', 'Specific Days'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    address = models.TextField()
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    skills = models.TextField(help_text="List your skills separated by commas")
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='FLEXIBLE')
    hours_available = models.IntegerField(help_text="Hours available per week", default=5)
    motivation = models.TextField(help_text="Why do you want to volunteer?")
    emergency_contact_name = models.CharField(max_length=100)
    emergency_contact_phone = models.CharField(max_length=20)
    profile_picture = models.ImageField(upload_to='volunteer_profiles/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Volunteer'
        verbose_name_plural = 'Volunteers'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def age(self):
        today = datetime.date.today()
        return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))


class Opportunity(models.Model):
    """Model representing a volunteer opportunity."""
    
    CATEGORY_CHOICES = [
        ('EDUCATION', 'Education'),
        ('HEALTH', 'Health'),
        ('ENVIRONMENT', 'Environment'),
        ('COMMUNITY', 'Community Service'),
        ('ADMIN', 'Administrative'),
        ('FUNDRAISING', 'Fundraising'),
        ('EVENTS', 'Events'),
        ('OTHER', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('CLOSED', 'Closed'),
        ('FILLED', 'Filled'),
        ('DRAFT', 'Draft'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    required_skills = models.TextField(help_text="Required skills separated by commas")
    location = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    time_commitment = models.CharField(max_length=100, help_text="e.g., 10 hours per week")
    volunteers_needed = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Volunteer Opportunity'
        verbose_name_plural = 'Volunteer Opportunities'
    
    def __str__(self):
        return self.title
    
    @property
    def applications_count(self):
        return self.application_set.count()
    
    @property
    def is_open(self):
        return self.status == 'OPEN' and self.start_date <= datetime.date.today() <= self.end_date


class Application(models.Model):
    """Model representing a volunteer application for an opportunity."""
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
        ('WITHDRAWN', 'Withdrawn'),
    ]
    
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    opportunity = models.ForeignKey(Opportunity, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    cover_letter = models.TextField(help_text="Why are you interested in this opportunity?")
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-applied_at']
        verbose_name = 'Application'
        verbose_name_plural = 'Applications'
        unique_together = ['volunteer', 'opportunity']
    
    def __str__(self):
        return f"{self.volunteer.full_name} - {self.opportunity.title}"


class Shift(models.Model):
    """Model representing a volunteer shift."""
    
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('MISSED', 'Missed'),
    ]
    
    application = models.ForeignKey(Application, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    location = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')
    notes = models.TextField(blank=True, help_text="Any notes about this shift")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['date', 'start_time']
        verbose_name = 'Shift'
        verbose_name_plural = 'Shifts'
    
    def __str__(self):
        return f"{self.application.volunteer.full_name} - {self.date}"
    
    @property
    def duration(self):
        start = datetime.datetime.combine(self.date, self.start_time)
        end = datetime.datetime.combine(self.date, self.end_time)
        return (end - start).total_seconds() / 3600  # Return hours


class Training(models.Model):
    """Model representing training sessions for volunteers."""
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    location = models.CharField(max_length=200)
    capacity = models.IntegerField()
    enrolled_volunteers = models.ManyToManyField(Volunteer, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['date']
        verbose_name = 'Training Session'
        verbose_name_plural = 'Training Sessions'
    
    def __str__(self):
        return self.title
    
    @property
    def spots_remaining(self):
        return self.capacity - self.enrolled_volunteers.count()


class ImpactReport(models.Model):
    """Model tracking volunteer impact and achievements."""
    
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE)
    opportunity = models.ForeignKey(Opportunity, on_delete=models.CASCADE)
    hours_logged = models.DecimalField(max_digits=5, decimal_places=2)
    date = models.DateField()
    description = models.TextField(help_text="Describe the impact of your work")
    beneficiaries_reached = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date']
        verbose_name = 'Impact Report'
        verbose_name_plural = 'Impact Reports'
    
    def __str__(self):
        return f"{self.volunteer.full_name} - {self.hours_logged} hours"
