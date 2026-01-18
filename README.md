# fastracker

A minimal Issue Tracker API built with FastAPI for experimenting and small projects.

## Prerequisites

- Python 3.10+
- pip (or pipenv)

## Install

Using pip:

```bash
pip install -r requirements.txt
```

Or with pipenv:

```bash
pipenv install --dev
pipenv run uvicorn app.main:app --reload
```

## Run (development)

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at http://localhost:8000 and OpenAPI docs at http://localhost:8000/docs

## API Endpoints

Base path: `/api/v1/issues`

- `GET /api/v1/issues` — list all issues
- `POST /api/v1/issues` — create an issue (body: `title`, `description`, `priority`)
- `GET /api/v1/issues/{issue_id}` — get a single issue
- `PUT /api/v1/issues/{issue_id}` — update an issue
- `DELETE /api/v1/issues/{issue_id}` — delete an issue

## Data Persistence

Issues are persisted to `app/data/issues.json` (via `app.storage`).

## Project Structure

- `app/` — application package
  - `main.py` — FastAPI app
  - `routes/issues.py` — issue endpoints
  - `schemas.py` — Pydantic schemas
  - `storage.py` — simple JSON-backed storage
  - `middleware/` — request middleware
  - `data/issues.json` — sample persisted data

## Notes

- This project is intended as a learning/demo app and uses a JSON file for storage.
- Consider swapping to a real database for production use.

## License

MIT-style (add your preferred license)
