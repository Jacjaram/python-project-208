setup: install collectstatic migrate

install:
	uv sync

start:
	uv run python manage.py runserver

start-server:
	uv run python manage.py runserver 0.0.0.0:3000

collectstatic:
	uv run python manage.py collectstatic --noinput

migrate:
	uv run python manage.py migrate

render-start:
	uv run gunicorn task_manager.wsgi

build:
	./build.sh

lint:
	uv run ruff check .

test:
	uv run coverage run manage.py test
	uv run coverage report --fail-under=90