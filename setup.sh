#!/usr/bin/env bash
set -euo pipefail

export PYTHONPATH="$(pwd):${PYTHONPATH:-}"

# Configure these in the shell or copy values from .env.example.
: "${DB_PASSWORD:?DB_PASSWORD must be set}"
: "${JWT_SECRET_KEY:?JWT_SECRET_KEY must be set}"

uvicorn run:app --host 0.0.0.0 --port 8009
