# ============================================================
# settings.py — The main configuration file for our Django app
# Think of this as the "control panel" for the whole backend
# ============================================================

from pathlib import Path
from decouple import config   # reads values from our .env file

# This finds the root folder of our project automatically
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key used by Django for security — keep this private in production!
SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-this-in-production')

# DEBUG=True shows detailed errors during development
# Set DEBUG=False in production so errors are hidden from users
DEBUG = config('DEBUG', default=True, cast=bool)

# List of allowed website addresses that can access this backend
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='*').split(',')

# ── Apps installed in our project ────────────────────────────
# Django comes with built-in apps (admin, auth, etc.)
# We add 'rest_framework' (for building APIs),
# 'corsheaders' (so frontend can talk to backend),
# and 'employees' (our own app we built)
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',    # helps us build REST APIs easily
    'corsheaders',       # allows our React frontend to call this API
    'employees',         # our custom app with Employee & Attendance logic
]

# ── Middleware = code that runs on every request/response ────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',   # must be near the top!
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'hrms_project.urls'  # where our URL routes are defined

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'hrms_project.wsgi.application'

# ── Database: PostgreSQL ──────────────────────────────────────
# We use PostgreSQL — a powerful, production-ready database
# All sensitive values (like password) come from the .env file
DATABASES = {
    'default': {
        'ENGINE':   'django.db.backends.postgresql',  # use PostgreSQL
        'NAME':     config('DB_NAME',     default='hrms_db'),       # database name
        'USER':     config('DB_USER',     default='postgres'),       # db username
        'PASSWORD': config('DB_PASSWORD', default=''),               # db password
        'HOST':     config('DB_HOST',     default='localhost'),      # where db is running
        'PORT':     config('DB_PORT',     default='5432'),           # default PostgreSQL port
    }
}

# ── REST Framework settings ───────────────────────────────────
# This tells Django REST Framework to always respond with JSON
# and to use our custom error formatter
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',  # always return JSON
    ],
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',      # always expect JSON input
    ],
    'EXCEPTION_HANDLER': 'employees.exceptions.custom_exception_handler',  # our custom errors
}

# ── CORS Settings ─────────────────────────────────────────────
# CORS = Cross-Origin Resource Sharing
# This allows our React app (running on localhost:3000)
# to make API calls to our Django backend (on localhost:8000)
CORS_ALLOWED_ORIGINS = config(
    'CORS_ALLOWED_ORIGINS',
    default='http://localhost:3000,http://127.0.0.1:3000'
).split(',')

# In development, allow all origins for convenience
CORS_ALLOW_ALL_ORIGINS = config('CORS_ALLOW_ALL_ORIGINS', default=True, cast=bool)

# ── General Settings ──────────────────────────────────────────
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
