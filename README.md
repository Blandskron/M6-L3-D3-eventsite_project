# EventSite — portal dinámico de eventos

Aplicación Django que publica eventos académicos con páginas responsivas, contenido dinámico, plantillas heredadas y componentes reutilizables de Bootstrap.

## Puesta en marcha

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd eventsite_project
python manage.py migrate
python manage.py createsuperuser  # opcional
python manage.py runserver
```

Rutas: inicio `http://127.0.0.1:8000/`, acerca de `http://127.0.0.1:8000/about/` y administración `http://127.0.0.1:8000/admin/`.

## Correspondencia con la pauta

| Requisito | Implementación |
|---|---|
| 3.1 Contenido estático | `STATIC_URL`, `STATICFILES_DIRS` y `static/css/style.css` cargado con `{% static %}`. |
| Navbar, Jumbotron y Footer | Componentes Bootstrap en `partials/navbar.html`, el hero de `home.html` y `partials/footer.html`. |
| Responsividad y navegación | Grid Bootstrap, `meta viewport`, navbar colapsable, etiquetas `{% url %}` y `get_absolute_url()`. |
| 3.2 Contenido dinámico | `HomeView` consulta eventos; `EventDetailView` obtiene uno por clave primaria; variables y filtros se renderizan en templates. |
| Páginas parciales | Inclusiones `{% include %}` para navbar, footer y tarjetas. |
| Vistas y herencia de vistas | Vistas basadas en clase que heredan de `ListView`, `DetailView` y `TemplateView`; `super()` amplía el contexto. |
| 3.3 Herencia de plantillas | `base.html` define `title`, `content` y `scripts`; las páginas usan `{% extends %}` y sobrescriben bloques. |
| 3.4 Control en plantillas | `{% for %}`, `{% empty %}`, `{% if %}`, `{% elif %}`, `{% else %}`, filtros `date`, `truncatewords`, `capfirst`, `linebreaksbr` y `pluralize`. |
| Modelo | `Event`, migraciones, representación, orden, URL canónica y administración configurable. |
| Manejo de errores y `raise` | `DetailView` genera 404 para identificadores inexistentes, existen handlers/templates para 404 y 500, y `Event.clean()` lanza `ValidationError` ante un destacado inválido. |
| Pruebas | Cobertura de modelo, admin, contexto, contenido, navegación, estados vacíos y 404. |

### MTV frente a MVC

Django denomina **Model–Template–View (MTV)** a su organización: el modelo representa datos, el template presenta la interfaz y la vista coordina la petición. Es equivalente práctico a MVC, donde la vista de Django cumple gran parte del rol de controlador y el template cumple el rol de vista.

### Notas sobre la pauta

- El lenguaje de templates de Django ofrece `for`, `if/elif/else` y `{% empty %}`, pero deliberadamente **no incluye `while`** para evitar lógica compleja en la capa de presentación.
- Los generadores y la sentencia `from ... import ...` pertenecen a Python, no al lenguaje de plantillas. En este proyecto se usa `from .models import Event`; los `QuerySet` se evalúan de forma diferida e iterable.
- La resolución busca primero los directorios configurados en `TEMPLATES["DIRS"]` y luego, con `APP_DIRS=True`, los directorios `templates/` de las aplicaciones instaladas. El namespace `events/` evita colisiones.

## Verificación

```powershell
python manage.py check
python manage.py makemigrations --check
python manage.py test
```

## Ejecución con Docker

La imagen instala las dependencias, el entrypoint aplica las migraciones y Docker Compose conserva SQLite en un volumen nombrado.

```powershell
docker compose up --build
```

Abre `http://localhost:8000/`. Para detener los servicios:

```powershell
docker compose down
```

Para eliminar también la base de datos persistente, usa explícitamente `docker compose down --volumes`.
