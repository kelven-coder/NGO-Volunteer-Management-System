# NGO Volunteer Management System

A comprehensive Django-based web application for managing volunteer activities, opportunities, and impact tracking for non-governmental organizations (NGOs).

## Features

- **Volunteer Management**: Complete registration and profile management for volunteers
- **Opportunity Listings**: Browse and filter volunteer opportunities by category and location
- **Application System**: Apply for opportunities and track application status
- **Shift Management**: Schedule and track volunteer shifts
- **Training Programs**: Enroll in training sessions to enhance skills
- **Impact Reporting**: Log volunteer hours and track community impact
- **Admin Dashboard**: Comprehensive admin interface for managing all aspects of the system

## Technology Stack

- **Backend Framework**: Django 4.2.7
- **Database**: SQLite (default)
- **Frontend**: HTML5, Bootstrap 5.1.3, Font Awesome 6.0.0
- **Image Handling**: Pillow 10.1.0

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd "NGO Volunteer System Group5"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Frontend: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## Project Structure

```
NGO Volunteer System Group5/
├── manage.py                          # Django management script
├── ngo_volunteer_system/              # Project configuration
│   ├── __init__.py
│   ├── settings.py                    # Django settings
│   ├── urls.py                        # Main URL configuration
│   ├── wsgi.py                        # WSGI configuration
│   └── asgi.py                        # ASGI configuration
├── volunteers/                        # Main application
│   ├── __init__.py
│   ├── models.py                      # Database models
│   ├── views.py                       # View functions
│   ├── forms.py                       # Form classes
│   ├── urls.py                        # Application URLs
│   ├── admin.py                       # Admin configuration
│   └── apps.py                        # App configuration
├── templates/                         # HTML templates
│   ├── base.html                      # Base template
│   └── volunteers/                    # Application-specific templates
│       ├── home.html
│       ├── register.html
│       ├── dashboard.html
│       ├── opportunities_list.html
│       ├── opportunity_detail.html
│       ├── apply_opportunity.html
│       ├── my_applications.html
│       ├── trainings_list.html
│       ├── create_profile.html
│       ├── edit_profile.html
│       └── submit_impact.html
├── static/                            # Static files (CSS, JS, images)
├── media/                             # User-uploaded media files
├── db.sqlite3                         # SQLite database (created after migrations)
└── requirements.txt                    # Python dependencies
```

## Database Models

### Volunteer
- Personal information (name, email, phone, address)
- Skills and availability
- Emergency contact details
- Profile picture

### Opportunity
- Title and description
- Category (Education, Health, Environment, etc.)
- Location and schedule
- Required skills and volunteer count

### Application
- Links volunteers to opportunities
- Status tracking (Pending, Accepted, Rejected, Withdrawn)
- Cover letter support

### Shift
- Scheduled volunteer work sessions
- Time and location details
- Status tracking

### Training
- Training session management
- Enrollment system
- Capacity management

### ImpactReport
- Hours logged by volunteers
- Impact description
- Beneficiary tracking

## Usage Guide

### For Volunteers

1. **Register**: Create an account and complete your volunteer profile
2. **Browse Opportunities**: Filter and search for volunteer opportunities
3. **Apply**: Submit applications with cover letters
4. **Track Applications**: Monitor application status in the dashboard
5. **Log Impact**: Record volunteer hours and community impact
6. **Enroll in Training**: Sign up for skill-building sessions

### For Administrators

1. **Access Admin Panel**: Login at `/admin/`
2. **Manage Volunteers**: View, edit, and deactivate volunteer accounts
3. **Create Opportunities**: Post new volunteer opportunities
4. **Review Applications**: Accept or reject volunteer applications
5. **Schedule Shifts**: Create and manage volunteer work shifts
6. **Organize Training**: Create training sessions and manage enrollments
7. **Track Impact**: Review volunteer impact reports

## Customization

### Changing the Database

Edit `ngo_volunteer_system/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database_name',
        'USER': 'your_database_user',
        'PASSWORD': 'your_database_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Modifying Settings

Key settings in `ngo_volunteer_system/settings.py`:
- `SECRET_KEY`: Change for production
- `DEBUG`: Set to `False` for production
- `ALLOWED_HOSTS`: Add your domain for production
- `STATIC_URL` and `MEDIA_URL`: Configure for production

## Security Considerations

1. **Change the SECRET_KEY** before deploying to production
2. **Set DEBUG = False** in production
3. **Configure ALLOWED_HOSTS** with your domain
4. **Use HTTPS** in production
5. **Regularly update dependencies**
6. **Implement proper authentication and authorization**
7. **Validate and sanitize all user inputs**

## Contributing

This is a group project for NGO Volunteer System Group5. When contributing:
- Follow Django best practices
- Maintain code consistency
- Test thoroughly before committing
- Document new features

## License

This project is created for educational purposes as part of a group project.

## Support

For issues or questions, please contact the development team or consult the Django documentation at https://docs.djangoproject.com/

## Acknowledgments

- Django Framework
- Bootstrap for responsive design
- Font Awesome for icons
- All group members who contributed to this project
