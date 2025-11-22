#!/bin/bash

# Collect static files
python manage.py collectstatic --noinput

# Apply database migrations
python manage.py migrate --noinput

# Create superuser if it doesn't exist
python manage.py shell << EOF
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created')
else:
    print('Superuser already exists')
EOF

# Populate sample data if database is empty
python manage.py shell << EOF
from doctors.models import Doctor
if Doctor.objects.count() == 0:
    import os
    os.system('python manage.py populate_doctors')
EOF

# Start Gunicorn
gunicorn --bind=0.0.0.0:8000 --timeout 600 doctor_recommendation.wsgi
