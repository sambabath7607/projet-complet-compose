#!/bin/sh
# Si une commande échoue, le script s'arrête
set -e

# 1. Créer ou mettre à jour les tables dans PostgreSQL
python manage.py migrate --noinput

# 2. Rassembler les fichiers statiques pour Nginx
python manage.py collectstatic --noinput

# 3. Démarrer le site
exec gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3