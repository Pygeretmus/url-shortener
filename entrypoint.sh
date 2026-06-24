#!/usr/bin/env bash
# exit on error
set -o errexit

echo -e "Migrating database...\n"
python manage.py migrate

echo -e "Creating superuser...\n"
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='$DJANGO_SUPERUSER_USERNAME').exists():
    User.objects.create_superuser('$DJANGO_SUPERUSER_USERNAME', '$DJANGO_SUPERUSER_EMAIL', '$DJANGO_SUPERUSER_PASSWORD')
    print('Superuser created.')
else:
    print('Superuser already exists, skipping.')
"

echo -e "Collecting static files...\n"
python manage.py collectstatic --noinput

echo -e "Starting web server...\n"
exec gunicorn \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --timeout 30 \
    configuration.wsgi:application
