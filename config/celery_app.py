import os

from celery import Celery
from django.conf import settings

# Change to prod
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.local")

app = Celery("")

app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks(lambda: settings.INSTALLED_APPS)
