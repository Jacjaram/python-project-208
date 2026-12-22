# Gestor de tareas

Aplicación web desarrollada con Django para gestionar tareas, usuarios, estados y etiquetas. Permite crear, editar, asignar y eliminar tareas, así como filtrarlas según diferentes criterios.

## Stack tecnológico

- Python 3.12
- Django
- PostgreSQL (producción)
- SQLite (desarrollo local)
- Bootstrap 5
- uv
- Ruff
- Coverage
- Gunicorn
- Render

## Requisitos

- Python 3.12 o superior
- [uv](https://docs.astral.sh/uv/)

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/Jacjaram/python-project-208.git
cd python-project-208
```

Instalar las dependencias:

```bash
uv sync
```

Aplicar las migraciones:

```bash
uv run python manage.py migrate
```

## Variables de entorno

La aplicación utiliza las siguientes variables de entorno:

| Variable | Descripción |
|---|---|
| `SECRET_KEY` | Clave secreta de Django. |
| `DEBUG` | Activa o desactiva el modo de depuración. |
| `DATABASE_URL` | URL de conexión a la base de datos. |
| `SENTRY_DSN` | DSN para el seguimiento de errores con Sentry. |

En desarrollo local, si no se configura `DATABASE_URL`, la aplicación utiliza SQLite.

En producción, configura las variables de entorno desde el panel de Render.

## Uso

Iniciar el servidor de desarrollo:

```bash
make start-server
```

La aplicación estará disponible en:

http://127.0.0.1:3000

## Comprobaciones de calidad

Ejecutar Ruff para revisar el código:

```bash
make lint
```

Ejecutar las pruebas automatizadas y comprobar la cobertura:

```bash
make test
```

La configuración de integración continua ejecuta estas comprobaciones automáticamente mediante GitHub Actions.

## Aplicación desplegada

https://python-project-208-1.onrender.com

## Acerca de Códica

[Códica](https://app.codica.la/) es una escuela de programación con programas de aprendizaje práctico, acompañamiento de mentores y proyectos reales.