import os
from pathlib import Path

from dotenv import load_dotenv

# Dossier principal du projet (là où se trouve manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# Lit le fichier .env et met ses valeurs dans os.environ
load_dotenv(BASE_DIR / ".env")


# ============================================================
#  WEB (DJANGO) : sécurité de base
# ============================================================
# OBLIGATOIRE : clé secrète qui signe les sessions
SECRET_KEY = os.environ["SECRET_KEY"]

# 1 = développement, 0 = production. Par défaut 0, le plus sûr
DEBUG = os.environ.get("DEBUG", "0") == "1"

# Les adresses auxquelles le site accepte de répondre
# split(",") coupe le texte à chaque virgule et donne une liste
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")


# ============================================================
#  WEB (DJANGO) : applications
# ============================================================
INSTALLED_APPS = [
    # Livrées avec Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Mes applications
    "accueil",
]


# ============================================================
#  WEB (DJANGO) : contrôles faits sur chaque demande
# ============================================================
# L'ordre est important, ne le changez pas
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# ============================================================
#  WEB (DJANGO) : adresses, démarrage et pages HTML
# ============================================================
ROOT_URLCONF = "config.urls"                  # fichier des adresses
WSGI_APPLICATION = "config.wsgi.application"  # utilisé par Gunicorn

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,  # cherche les pages dans chaque application
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# ============================================================
#  POSTGRESQL (service db) : la base de données
# ============================================================
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        # OBLIGATOIRES : pas de valeur par défaut
        "NAME": os.environ["DB_NAME"],
        "USER": os.environ["DB_USER"],
        "PASSWORD": os.environ["DB_PASSWORD"],
        # FACULTATIFS : localhost sur votre PC, "db" dans Compose
        "HOST": os.environ.get("DB_HOST", "localhost"),
        "PORT": os.environ.get("DB_PORT", "5432"),
    }
}


# ============================================================
#  REDIS (service redis) : le cache, une mémoire très rapide
# ============================================================
# localhost sur votre PC, "redis" dans Compose
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": os.environ.get("REDIS_URL", "redis://localhost:6379/0"),
    }
}


# ============================================================
#  NGINX (service nginx) : fichiers statiques et médias
# ============================================================
# STATIQUES : CSS, JavaScript et images du site
STATIC_URL = "/static/"                 # adresse vue par le navigateur
STATIC_ROOT = BASE_DIR / "staticfiles"  # dossier que Nginx va lire

# MÉDIAS : fichiers envoyés par les visiteurs
MEDIA_URL = "/media/"                   # adresse vue par le navigateur
MEDIA_ROOT = BASE_DIR / "media"         # dossier que Nginx va lire


# ============================================================
#  TRAEFIK (service traefik) : HTTPS et formulaires
# ============================================================
# Sites autorisés à envoyer des formulaires, avec http:// ou https://
CSRF_TRUSTED_ORIGINS = os.environ.get("CSRF_TRUSTED_ORIGINS", "http://localhost").split(",")

# 0 sur votre PC, 1 en production
if os.environ.get("SITE_HTTPS", "0") == "1":
    # Traefik reçoit le HTTPS et le signale à Django avec cet en-tête
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    # Les cookies voyagent seulement en HTTPS
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True


# ============================================================
#  WEB (DJANGO) : règles des mots de passe
# ============================================================
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# ============================================================
#  WEB (DJANGO) : langue et heure
# ============================================================
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True


# ============================================================
#  WEB (DJANGO) : emails
# ============================================================
# Développement seulement : l'email s'affiche dans le terminal
MAILERS = {
    "default": {"BACKEND": "django.core.mail.backends.console.EmailBackend"},
}