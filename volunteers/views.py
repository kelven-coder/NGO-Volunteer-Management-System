from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, Count, Sum
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Volunteer, Opportunity, Application, Shift, Training, ImpactReport
from .forms import VolunteerRegistrationForm, VolunteerProfileForm, OpportunityForm, ApplicationForm, ImpactReportForm


def home(request):
    """Home page view."""
    opportunities = Opportunity.objects.filter(status='OPEN')[:6]
    total_volunteers = Volunteer.objects.filter(is_active=True).count()
    total_opportunities = Opportunity.objects.filter(status='OPEN').count()
    
    context = {
        'opportunities': opportunities,
        'total_volunteers': total_volunteers,
        'total_opportunities': total_opportunities,
    }
    return render(request, 'volunteers/home.html', context)


def register(request):
    """Volunteer registration view."""
    if request.method == 'POST':
        form = VolunteerRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            # Create User account
            user = User.objects.create_user(
                username=form.cleaned_data['email'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            
            # Create Volunteer profile
            volunteer = form.save(commit=False)
            volunteer.user = user
            volunteer.save()
            
            # Log the user in
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to our volunteer community.')
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerRegistrationForm()
    
    return render(request, 'volunteers/register.html', {'form': form})


@login_required
def volunteer_dashboard(request):
    """Volunteer dashboard view."""
    try:
        volunteer = request.user.volunteer
    except Volunteer.DoesNotExist:
        messages.error(request, 'Please complete your volunteer profile.')
        return redirect('create_profile')
    
    # Get volunteer's applications
    applications = Application.objects.filter(volunteer=volunteer).select_related('opportunity')
    
    # Get volunteer's shifts
    shifts = Shift.objects.filter(application__volunteer=volunteer).select_related('application__opportunity')
    
    # Get volunteer's impact
    total_hours = ImpactReport.objects.filter(volunteer=volunteer).aggregate(
        total=Sum('hours_logged')
    )['total'] or 0
    
    # Get available opportunities
    applied_opportunity_ids = applications.values_list('opportunity_id', flat=True)
    available_opportunities = Opportunity.objects.filter(
        status='OPEN'
    ).exclude(id__in=applied_opportunity_ids)
    
    # Get upcoming trainings
    upcoming_trainings = Training.objects.filter(
        date__gte=timezone.now().date()
    ).order_by('date')[:5]
    
    context = {
        'volunteer': volunteer,
        'applications': applications,
        'shifts': shifts.filter(date__gte=timezone.now().date()),
        'past_shifts': shifts.filter(date__lt=timezone.now().date()),
        'total_hours': total_hours,
        'available_opportunities': available_opportunities[:5],
        'upcoming_trainings': upcoming_trainings,
    }
    return render(request, 'volunteers/dashboard.html', context)


@login_required
def create_profile(request):
    """Create volunteer profile for existing users."""
    try:
        volunteer = request.user.volunteer
        return redirect('volunteer_dashboard')
    except Volunteer.DoesNotExist:
        pass
    
    if request.method == 'POST':
        form = VolunteerProfileForm(request.POST, request.FILES)
        if form.is_valid():
            volunteer = form.save(commit=False)
            volunteer.user = request.user
            volunteer.email = request.user.email
            volunteer.save()
            messages.success(request, 'Profile created successfully!')
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerProfileForm()
    
    return render(request, 'volunteers/create_profile.html', {'form': form})


@login_required
def edit_profile(request):
    """Edit volunteer profile view."""
    try:
        volunteer = request.user.volunteer
    except Volunteer.DoesNotExist:
        return redirect('create_profile')
    
    if request.method == 'POST':
        form = VolunteerProfileForm(request.POST, request.FILES, instance=volunteer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerProfileForm(instance=volunteer)
    
    return render(request, 'volunteers/edit_profile.html', {'form': form, 'volunteer': volunteer})


def opportunities_list(request):
    """List all volunteer opportunities."""
    opportunities = Opportunity.objects.filter(status='OPEN').select_related()
    
    # Filter by category
    category = request.GET.get('category')
    if category:
        opportunities = opportunities.filter(category=category)
    
    # Search functionality
    search = request.GET.get('search')
    if search:
        opportunities = opportunities.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(required_skills__icontains=search) |
            Q(location__icontains=search)
        )
    
    context = {
        'opportunities': opportunities,
        'category': category,
        'search': search,
    }
    return render(request, 'volunteers/opportunities_list.html', context)


def opportunity_detail(request, opportunity_id):
    """Detail view for a specific opportunity."""
    opportunity = get_object_or_404(Opportunity, id=opportunity_id)
    is_applied = False
    
    if request.user.is_authenticated:
        try:
            volunteer = request.user.volunteer
            is_applied = Application.objects.filter(
                volunteer=volunteer,
                opportunity=opportunity
            ).exists()
        except Volunteer.DoesNotExist:
            pass
    
    context = {
        'opportunity': opportunity,
        'is_applied': is_applied,
    }
    return render(request, 'volunteers/opportunity_detail.html', context)


@login_required
def apply_opportunity(request, opportunity_id):
    """Apply for a volunteer opportunity."""
    opportunity = get_object_or_404(Opportunity, id=opportunity_id)
    
    try:
        volunteer = request.user.volunteer
    except Volunteer.DoesNotExist:
        messages.error(request, 'Please complete your volunteer profile first.')
        return redirect('create_profile')
    
    # Check if already applied
    if Application.objects.filter(volunteer=volunteer, opportunity=opportunity).exists():
        messages.warning(request, 'You have already applied for this opportunity.')
        return redirect('opportunity_detail', opportunity_id=opportunity.id)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.volunteer = volunteer
            application.opportunity = opportunity
            application.save()
            messages.success(request, 'Application submitted successfully!')
            return redirect('volunteer_dashboard')
    else:
        form = ApplicationForm()
    
    context = {
        'form': form,
        'opportunity': opportunity,
    }
    return render(request, 'volunteers/apply_opportunity.html', context)


@login_required
def my_applications(request):
    """View all applications by the volunteer."""
    try:
        volunteer = request.user.volunteer
    except Volunteer.DoesNotExist:
        messages.error(request, 'Please complete your volunteer profile first.')
        return redirect('create_profile')
    
    applications = Application.objects.filter(volunteer=volunteer).select_related('opportunity')
    
    context = {
        'applications': applications,
    }
    return render(request, 'volunteers/my_applications.html', context)


@login_required
def withdraw_application(request, application_id):
    """Withdraw an application."""
    application = get_object_or_404(Application, id=application_id)
    
    if application.volunteer.user != request.user:
        messages.error(request, 'You can only withdraw your own applications.')
        return redirect('my_applications')
    
    if application.status != 'PENDING':
        messages.error(request, 'You can only withdraw pending applications.')
        return redirect('my_applications')
    
    application.status = 'WITHDRAWN'
    application.save()
    messages.success(request, 'Application withdrawn successfully.')
    return redirect('my_applications')


@login_required
def submit_impact_report(request):
    """Submit an impact report."""
    try:
        volunteer = request.user.volunteer
    except Volunteer.DoesNotExist:
        messages.error(request, 'Please complete your volunteer profile first.')
        return redirect('create_profile')
    
    # Get opportunities the volunteer has been accepted for
    accepted_opportunities = Opportunity.objects.filter(
        application__volunteer=volunteer,
        application__status='ACCEPTED'
    ).distinct()
    
    if request.method == 'POST':
        form = ImpactReportForm(request.POST)
        if form.is_valid():
            impact_report = form.save(commit=False)
            impact_report.volunteer = volunteer
            impact_report.save()
            messages.success(request, 'Impact report submitted successfully!')
            return redirect('volunteer_dashboard')
    else:
        form = ImpactReportForm()
        form.fields['opportunity'].queryset = accepted_opportunities
    
    context = {
        'form': form,
    }
    return render(request, 'volunteers/submit_impact.html', context)


def trainings_list(request):
    """List all training sessions."""
    trainings = Training.objects.filter(date__gte=timezone.now().date()).order_by('date')
    
    context = {
        'trainings': trainings,
    }
    return render(request, 'volunteers/trainings_list.html', context)


@login_required
def enroll_training(request, training_id):
    """Enroll in a training session."""
    training = get_object_or_404(Training, id=training_id)
    
    try:
        volunteer = request.user.volunteer
    except Volunteer.DoesNotExist:
        messages.error(request, 'Please complete your volunteer profile first.')
        return redirect('create_profile')
    
    if training.enrolled_volunteers.filter(id=volunteer.id).exists():
        messages.warning(request, 'You are already enrolled in this training.')
        return redirect('trainings_list')
    
    if training.spots_remaining <= 0:
        messages.error(request, 'This training is already full.')
        return redirect('trainings_list')
    
    training.enrolled_volunteers.add(volunteer)
    messages.success(request, 'Successfully enrolled in the training!')
    return redirect('trainings_list')
