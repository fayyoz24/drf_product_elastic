#!/bin/bash
set -e


python manage.py migrate --noinput
python manage.py collectstatic --noinput


# create superuser if env provided (optional)
# python manage.py createsuperuser --noinput --username admin --email admin@example.com || true


# run server
gunicorn project.wsgi:application --bind 0.0.0.0:8000