"""
ASGI config for ngo_volunteer_system project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ngo_volunteer_system.settings')

application = get_asgi_application()
