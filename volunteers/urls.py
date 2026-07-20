from django.urls import path
from . import views

urlpatterns = [
    # Home and Authentication
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    
    # Volunteer Profile
    path('dashboard/', views.volunteer_dashboard, name='volunteer_dashboard'),
    path('profile/create/', views.create_profile, name='create_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    
    # Opportunities
    path('opportunities/', views.opportunities_list, name='opportunities_list'),
    path('opportunities/<int:opportunity_id>/', views.opportunity_detail, name='opportunity_detail'),
    path('opportunities/<int:opportunity_id>/apply/', views.apply_opportunity, name='apply_opportunity'),
    
    # Applications
    path('applications/', views.my_applications, name='my_applications'),
    path('applications/<int:application_id>/withdraw/', views.withdraw_application, name='withdraw_application'),
    
    # Impact Reports
    path('impact/submit/', views.submit_impact_report, name='submit_impact'),
    
    # Trainings
    path('trainings/', views.trainings_list, name='trainings_list'),
    path('trainings/<int:training_id>/enroll/', views.enroll_training, name='enroll_training'),
]
