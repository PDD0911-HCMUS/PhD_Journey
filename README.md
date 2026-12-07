# PhD Journey

Research application for scene-graph generation and image retrieval. The HTTP
layer uses FastAPI; the research implementations remain grouped by controller.

`Controller/RAGInteractIRController` is an independent submodule and is not
loaded or modified by the main FastAPI application.

## Main API

The application registers these route groups:

- `/sgg`: RelTR scene-graph generation.
- `/rev_v2`: IRESG gallery creation and image retrieval.
- `/page`: page-management endpoints.
- `/user`: registration and login.
- `/role`: role management.
- `/util`: database connectivity check.
- `/health`: process health check.

Interactive OpenAPI documentation is available at `/docs`; ReDoc is at `/redoc`.
RelTR and IRESG are loaded lazily on their first request so that API startup does
not load the ML checkpoints.

## Local setup

Python 3.10 is the currently supported runtime.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1`.

Set the variables shown in `.env.example`. The application reads environment
variables directly; it does not load `.env` automatically.

```bash
export DB_PASSWORD="your-password"
export JWT_SECRET_KEY="your-long-random-secret"
uvicorn run:app --host 0.0.0.0 --port 8009
```

Windows PowerShell equivalent:

```powershell
$env:DB_PASSWORD="your-password"
$env:JWT_SECRET_KEY="your-long-random-secret"
uvicorn run:app --host 0.0.0.0 --port 8009
```

## Project structure

- `app_factory.py`: creates and configures the FastAPI application.
- `run.py`: ASGI entrypoint.
- `config.py`: database, dataset, checkpoint, and model configuration.
- `Controller/`: API controllers and research pipelines.
- `Entities/`: generated SQLAlchemy models and serialization schemas.
- `Datasets/`: local datasets and uploaded files (not tracked by Git).
- `Checkpoint/`: model weights.
- `Images/`: paper figures and experiment visualizations.
