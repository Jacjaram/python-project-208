# Gestor de tareas

[![hexlet-check](https://github.com/Jacjaram/python-project-208/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Jacjaram/python-project-208/actions)

Aplicación web desarrollada con Django para gestionar tareas, usuarios, estados y etiquetas. Permite crear, editar, asignar y eliminar tareas, así como filtrar tareas según diferentes criterios.

Proyecto de aprendizaje de Códica: https://app.codica.la/programs/python

Así debería funcionar: https://files.hexlet.app/a/64zdfp

## Stack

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
- Sentry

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

## Variables de entorno

La aplicación utiliza las siguientes variables de entorno:

| Variable | Descripción |
|---|---|
| `SECRET_KEY` | Clave secreta de Django. |
| `DEBUG` | Activa o desactiva el modo de depuración. |
| `DATABASE_URL` | URL de conexión a la base de datos. |
| `SENTRY_DSN` | DSN para el seguimiento de errores con Sentry. |

En desarrollo local, las variables se pueden configurar desde la terminal:

```bash
export SECRET_KEY='tu-clave-secreta'
export DEBUG=True
```

Si no se configura `DATABASE_URL`, la aplicación utiliza SQLite de forma predeterminada.

En producción, las variables de entorno se configuran desde el panel de Render. El modo de depuración debe permanecer desactivado (`DEBUG=False`).

`SENTRY_DSN` es opcional.

## Migraciones

Aplicar las migraciones de la base de datos:

```bash
uv run python manage.py migrate
```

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

La integración continua ejecuta estas comprobaciones automáticamente mediante GitHub Actions.

## Aplicación desplegada

https://python-project-208-1.onrender.com

## Pruebas automáticas de Códica

Las pruebas se ejecutan automáticamente en cada commit. El archivo `.github/workflows/hexlet-check.yml` es el responsable de ejecutarlas. No debe eliminarse ni renombrarse.

## Acerca de Códica

[Códica](https://app.codica.la/) es una escuela de programación con programas de aprendizaje práctico, acompañamiento de mentores y proyectos reales que quedan en el currículum de sus estudiantes. Este repositorio es uno de esos proyectos.