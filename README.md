## Paso a paso para crear el proyecto `eventsite_project`

1. Crear entorno virtual

```bash
python -m venv venv
```

2. Activar entorno virtual (Windows)

```bash
venv\Scripts\activate
```

3. Actualizar pip

```bash
python -m pip install --upgrade pip
```

4. Instalar Django

```bash
pip install django
```

5. Verificar instalación

```bash
django-admin --version
```

6. Crear proyecto

```bash
django-admin startproject eventsite_project
```

7. Entrar al proyecto

```bash
cd eventsite_project
```

8. Crear aplicación

```bash
python manage.py startapp events
```

9. Registrar app en `eventsite_project/settings.py`

```python
INSTALLED_APPS = [
    ...
    'events',
]
```

10. Configurar archivos estáticos en `eventsite_project/settings.py`

```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / "static",
]
```

11. Crear archivos de la app `events`

* `events/models.py`
* `events/views.py`
* `events/urls.py`

12. Crear templates
    Crear carpeta:
    `events/templates/events/`
    Crear archivos:

* `base.html`
* `home.html`
* `detail.html`
* `about.html`

13. Crear carpeta de estáticos
    Crear:
    `static/css/style.css`

14. Conectar rutas en `eventsite_project/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('events.urls', namespace='events')),
]
```

15. Crear migraciones

```bash
python manage.py makemigrations
```

16. Aplicar migraciones

```bash
python manage.py migrate
```

17. Crear superusuario (opcional)

```bash
python manage.py createsuperuser
```

18. Ejecutar servidor

```bash
python manage.py runserver
```

19. Abrir en navegador

* Inicio: `http://127.0.0.1:8000/`
* Acerca: `http://127.0.0.1:8000/about/`
* Admin: `http://127.0.0.1:8000/admin/`
