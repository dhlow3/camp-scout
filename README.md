# Camp Scout API

A small FastAPI service for managing camping trips with SQLite.

## Features

- Create, list, retrieve, and delete trips
- Tags are stored as comma-separated values and returned as a list
- Uses SQLAlchemy ORM with SQLite by default
- Ready for Render deployment

## Run locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the app:

```bash
uvicorn main:app --reload
```

3. Open docs at `http://127.0.0.1:8000/docs`

## API Endpoints

- `GET /` — health check
- `POST /trips` — create a trip
- `GET /trips` — list all trips
- `GET /trips/{trip_id}` — fetch a single trip
- `DELETE /trips/{trip_id}` — delete a trip

## Deployment on Render

Render can deploy this app in with the following settings.

### Recommended Render settings

- Environment: `Python`
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Environment variables

- `DATABASE_URL` (optional)
  - Default: `sqlite:///./camp_scout.db`
  - Example for Render: `sqlite:///./camp_scout.db`

> Note: SQLite works on Render, but file-based databases are not persisted across deploys or instance restarts. For a production-ready deployment, switch to PostgreSQL.
