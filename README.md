# Gestor de tareas


[![hexlet-check](https://github.com/Jacjaram/python-project-208/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Jacjaram/python-project-208/actions)

[![Quality Checks](https://github.com/Jacjaram/python-project-208/actions/workflows/quality.yml/badge.svg)](https://github.com/Jacjaram/python-project-208/actions/workflows/quality.yml)

Aplicación web desarrollada con Django para gestionar tareas, usuarios, estados y etiquetas. Permite crear, editar, asignar y eliminar tareas, así como filtrar tareas según diferentes criterios.

Proyecto de aprendizaje de Códica: https://app.codica.la/programs/python

Así debería funcionar: https://files.hexlet.app/a/64zdfp

## Stack

- Python 3.12
- Django
- PostgreSQL (producción)
- SQLite (desarrollo local)
- Tailwind CSS (vía npm, precompilado a `static/css/output.css`)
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
- Node.js 20 o superior y npm (solo para recompilar los estilos de Tailwind)

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/Jacjaram/python-project-208.git
cd python-project-208