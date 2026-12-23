
setup:
	uv sync
	uv run python manage.py migrate

install:
	uv sync

start-server:
	uv run python manage.py runserver 0.0.0.0:3000

collectstatic:
	uv run python manage.py collectstatic --noinput

migrate:
	uv run python manage.py migrate

render-start:
	uv run python manage.py migrate
	uv run gunicorn task_manager.wsgi

start:
	uv run python manage.py runserver

build:
	./build.sh

lint:
	uv run ruff check .

test:
	uv run coverage run manage.py test
	uv run coverage report --fail-under=93