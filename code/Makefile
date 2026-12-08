
setup:
	pwd
	ls -la
	ls -la pyproject.toml uv.lock
	uv sync

install:
	uv sync

start-server:
	uv run python manage.py runserver 0.0.0.0:3000

collectstatic:
	uv run python manage.py collectstatic --noinput

migrate:
	uv run python manage.py migrate

render-start:
	uv run gunicorn task_manager.wsgi

start:
	uv run python manage.py runserver
