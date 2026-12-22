from pathlib import Path
import os

import pymysql
from dotenv import load_dotenv


pymysql.install_as_MySQLdb()


# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent


# =========================================================
# ENVIRONMENT VARIABLES
# =========================================================

load_dotenv(BASE_DIR / ".env")


# =========================================================
# SECRET KEY
# =========================================================

SECRET_KEY = os.getenv("SECRET_KEY", "")


# =========================================================
# DEBUG
# =========================================================

DEBUG = os.getenv("DEBUG", "False").strip().lower() in {
    "true",
    "1",
    "yes",
    "on",
}


# =========================================================
# ALLOWED HOSTS
# =========================================================

ALLOWED_HOSTS = [".vercel.app", "localhost", "127.0.0.1"]
ALLOWED_HOSTS.extend(
    host.strip()
    for host in os.getenv("ALLOWED_HOSTS", "").split(",")
    if host.strip() and host.strip() not in ALLOWED_HOSTS
)


# =========================================================
# CSRF TRUSTED ORIGINS
# =========================================================

CSRF_TRUSTED_ORIGINS = ["https://*.vercel.app"]


# =========================================================
# INSTALLED APPS
# =========================================================

INSTALLED_APPS = [

    # Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # CampusSync apps
    "accounts",
    "students",
    "faculty",
    "academics",
    "attendance",
    "assignments",
    "library",
    "timetable",
    "events",
    "reports",
    "marks",
    "notifications",
]


# =========================================================
# MIDDLEWARE
# =========================================================

MIDDLEWARE = [

    "django.middleware.security.SecurityMiddleware",

    "whitenoise.middleware.WhiteNoiseMiddleware",

    "django.contrib.sessions.middleware.SessionMiddleware",

    "django.middleware.common.CommonMiddleware",

    "django.middleware.csrf.CsrfViewMiddleware",

    "django.contrib.auth.middleware.AuthenticationMiddleware",

    "django.contrib.messages.middleware.MessageMiddleware",

    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# =========================================================
# ROOT URL CONFIGURATION
# =========================================================

ROOT_URLCONF = "config.urls"


# =========================================================
# TEMPLATES
# =========================================================

TEMPLATES = [

    {
        "BACKEND":
            "django.template.backends.django.DjangoTemplates",

        "DIRS": [
            BASE_DIR / "templates"
        ],

        "APP_DIRS": True,

        "OPTIONS": {

            "context_processors": [

                "django.template.context_processors.request",

                "django.contrib.auth.context_processors.auth",

                "django.contrib.messages.context_processors.messages",

            ],
        },
    },
]


# =========================================================
# WSGI
# =========================================================

WSGI_APPLICATION = "config.wsgi.application"


# =========================================================
# DATABASE
# =========================================================

DB_HOST = os.getenv("DB_HOST", "").strip()

if DB_HOST:
    is_local_mysql = DB_HOST.lower() in {"localhost", "127.0.0.1", "::1"}
    database_options = {"charset": "utf8mb4"}
    if is_local_mysql:
        database_engine = "django.db.backends.mysql"
    else:
        import certifi

        database_engine = "django_tidb"
        database_options["ssl"] = {"ca": certifi.where()}

    DATABASES = {
        "default": {
            "ENGINE": database_engine,
            "NAME": os.getenv("DB_NAME", "test"),
            "USER": os.getenv("DB_USER"),
            "PASSWORD": os.getenv("DB_PASSWORD", ""),
            "HOST": DB_HOST,
            "PORT": os.getenv("DB_PORT", "3306" if is_local_mysql else "4000"),
            "OPTIONS": database_options,
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }


# =========================================================
# CUSTOM USER MODEL
# =========================================================

AUTH_USER_MODEL = "accounts.User"


# =========================================================
# PASSWORD VALIDATION
# =========================================================

AUTH_PASSWORD_VALIDATORS = [

    {
        "NAME":
            "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },

    {
        "NAME":
            "django.contrib.auth.password_validation.MinimumLengthValidator",
    },

    {
        "NAME":
            "django.contrib.auth.password_validation.CommonPasswordValidator",
    },

    {
        "NAME":
            "django.contrib.auth.password_validation.NumericPasswordValidator",
    },

]


# =========================================================
# LANGUAGE
# =========================================================

LANGUAGE_CODE = "en-us"


# =========================================================
# TIME ZONE
# =========================================================

TIME_ZONE = "Asia/Kolkata"


# =========================================================
# INTERNATIONALIZATION
# =========================================================

USE_I18N = True

USE_TZ = True


# =========================================================
# MEDIA FILES
# =========================================================

MEDIA_URL = "/media/"

# Uploads do not persist on Vercel; use external storage (Cloudinary/S3/Supabase) for file uploads.
MEDIA_ROOT = BASE_DIR / "media"


# =========================================================
# STATIC FILES
# =========================================================

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / "staticfiles_build" / "static"
STATICFILES_DIRS = [BASE_DIR / "static"] if (BASE_DIR / "static").is_dir() else []


# =========================================================
# WHITENOISE
# =========================================================

STORAGES = {

    "default": {

        "BACKEND":
            "django.core.files.storage.FileSystemStorage",

    },

    "staticfiles": {

        "BACKEND":
            "whitenoise.storage.CompressedStaticFilesStorage",

    },

}


# =========================================================
# DEFAULT PRIMARY KEY
# =========================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# =========================================================
# LOGIN / LOGOUT
# =========================================================

LOGIN_URL = "/accounts/student-login/"

LOGIN_REDIRECT_URL = "/"

LOGOUT_REDIRECT_URL = "/accounts/student-login/"