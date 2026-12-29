"""Production settings for deployment."""

from .base import *

DEBUG = False
ALLOWED_HOSTS = []  # Fill with real hosts
SECRET_KEY = os.environ['DJANGO_SECRET_KEY']