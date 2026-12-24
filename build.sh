
#!/usr/bin/env bash
set -e

# Instalar Node.js y compilar Tailwind
npm ci
npm run build:css

# Instalar uv
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"

# Preparar el proyecto Django
make install
make collectstatic
make migrate
