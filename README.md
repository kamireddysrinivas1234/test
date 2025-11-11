
# FastAPI Calculator + Users — 100% Coverage (CI ready)

- `pytest.ini` enforces `--cov-fail-under=100`
- GitHub Actions workflow: `.github/workflows/ci.yml`
- Docker: `docker-compose.yml` (API + Postgres + pgAdmin)

## Local run
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
uvicorn app.main:app --reload
```

## Docker
```bash
cp .env.example .env
docker compose up --build -d
# App: http://localhost:8000
# pgAdmin: http://localhost:5050  (admin@local.dev / admin123)
# DB URL for host tools: postgresql+psycopg2://postgres:postgres@localhost:5433/fastapi_db
```

## CI
Push to GitHub; Actions will run the tests and fail if coverage < 100%.
