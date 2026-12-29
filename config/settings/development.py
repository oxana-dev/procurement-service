"""Development settings for local work."""

import os

from .base import *

DEBUG = os.environ.get('DJANGO_DEBUG', 'True') == 'True'
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-dev-only')