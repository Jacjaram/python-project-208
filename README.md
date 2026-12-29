# Gestor de tareas

[![hexlet-check](https://github.com/Jacjaram/python-project-208/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Jacjaram/python-project-208/actions)

[![Quality Checks](https://github.com/Jacjaram/python-project-208/actions/workflows/quality.yml/badge.svg)](https://github.com/Jacjaram/python-project-208/actions/workflows/quality.yml)

Aplicación web desarrollada con Django para gestionar tareas, usuarios, estados y etiquetas.

Proyecto de aprendizaje de Códica: https://app.codica.la/programs/python

## Stack

- Python 3.12
- Django
- PostgreSQL (producción)
- SQLite (desarrollo local)
- Tailwind CSS (precompilado a `static/css/output.css`)
- uv
- Ruff
- Coverage
- Gunicorn
- Render
- Sentry
- python-dotenv

## Requisitos

- Python 3.12 o superior
- [uv](https://docs.astral.sh/uv/)
- Node.js 20 o superior y npm (solo para recompilar Tailwind)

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

Configurar las variables de entorno:

```bash
cp .env.example .env
```

Aplicar las migraciones:

```bash
make migrate
```

## Variables de entorno

| Variable | Descripción |
|---|---|
| `SECRET_KEY` | Clave secreta de Django (obligatoria). |
| `DEBUG` | Modo depuración (`True` en local, `False` en producción). |
| `DATABASE_URL` | URL de la base de datos. Si no se define, se usa SQLite. |
| `SENTRY_DSN` | DSN de Sentry (opcional). |
| `SENTRY_ENVIRONMENT` | Entorno de Sentry (por defecto `production`). |

Copia `.env.example` a `.env` y rellena los valores:

```bash
cp .env.example .env
```

En producción, las variables se configuran desde el panel de Render. `SECRET_KEY` es obligatoria: la aplicación no arranca sin ella.

## Estilos (Tailwind CSS)

Los estilos se compilan con Tailwind CLI y se sirven desde `static/css/output.css` (el archivo compilado está commiteado en el repositorio).

Si modificas plantillas y quieres regenerar los estilos:

```bash
npm ci
npm run build:css
```

## Migraciones

Aplicar las migraciones de la base de datos:

```bash
make migrate
```

## Uso

Iniciar el servidor de desarrollo:

```bash
make start
```

La aplicación estará disponible en:

http://127.0.0.1:8000

También puedes usar `make start-server`, que escucha en `0.0.0.0:3000`.

## Comprobaciones de calidad

Ejecutar Ruff:

```bash
make lint
```

Ejecutar las pruebas automatizadas y comprobar la cobertura:

```bash
make test
```

La integración continua ejecuta estas comprobaciones mediante GitHub Actions y falla si la cobertura baja del umbral configurado (90%).

## Despliegue

El proyecto se despliega en Render como web service. El script `build.sh` instala las dependencias, compila los estilos, recopila los estáticos y aplica las migraciones. El servicio se arranca con `make render-start` (gunicorn).

## Aplicación desplegada

https://python-project-208-1.onrender.com

## Pruebas automáticas de Códica

Las pruebas se ejecutan automáticamente en cada commit. El archivo `.github/workflows/hexlet-check.yml` es el responsable de ejecutarlas. No debe eliminarse ni renombrarse.

## Acerca de Códica

[Códica](https://app.codica.la/) es una escuela de programación con programas de aprendizaje práctico, acompañamiento de mentores y proyectos reales que quedan en el currículum de sus estudiantes. Este repositorio es uno de esos proyectos.