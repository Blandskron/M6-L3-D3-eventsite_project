#!/bin/sh
set -eu

echo "Aplicando migraciones de la base de datos..."
python manage.py migrate --noinput

echo "Iniciando EventSite..."
exec "$@"
