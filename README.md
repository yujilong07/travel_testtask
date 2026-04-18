# Travel Planner API

A REST API for managing travel projects using artworks from the [Art Institute of Chicago](https://api.artic.edu/docs/) as places to visit.

## Tech Stack

- **FastAPI** — web framework
- **SQLite** — database (via SQLAlchemy)
- **httpx** — async HTTP client for Art Institute API

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive Swagger docs: `http://localhost:8000/docs`

## Project Structure

```
├── main.py          # FastAPI app entry point
├── models.py        # SQLAlchemy models (Project, Place)
├── schemas.py       # Pydantic schemas
├── database.py      # DB engine and session
├── routes/
│   ├── projects.py  # Project endpoints
│   └── places.py    # Place endpoints
├── services/
│   └── art_api.py   # Art Institute of Chicago API client
└── requirements.txt
```

## API Endpoints

### Projects

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/projects` | Create a project (optionally with places) |
| `GET` | `/projects` | List all projects |
| `GET` | `/projects/{id}` | Get a single project |
| `PUT` | `/projects/{id}` | Update project info |
| `DELETE` | `/projects/{id}` | Delete project (only if no visited places) |

### Places

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/projects/{id}/places` | Add a place to a project |
| `GET` | `/projects/{id}/places` | List all places in a project |
| `GET` | `/projects/{id}/places/{place_id}` | Get a single place |
| `PATCH` | `/projects/{id}/places/{place_id}` | Update notes or mark as visited |

## Example Requests

**Create a project:**
```json
POST /projects
{
  "name": "Chicago 2026",
  "description": "Impressionists",
  "start_date": "2026-05-01"
}
```

**Create a project with places:**
```json
POST /projects
{
  "name": "Chicago 2026",
  "places": [
    { "external_id": 27992, "notes": "Must see!" },
    { "external_id": 28560 }
  ]
}
```

**Add a place to an existing project:**
```json
POST /projects/1/places
{
  "external_id": 27992,
  "notes": "Sunday on La Grande Jatte"
}
```

**Mark a place as visited:**
```json
PATCH /projects/1/places/1
{
  "is_visited": true
}
```

## Authentication

All endpoints are protected with HTTP Basic Auth.

Default credentials:

| Variable | Default |
|----------|---------|
| `AUTH_USERNAME` | `admin` |
| `AUTH_PASSWORD` | `secret` |

Override via environment variables before starting the server:

```bash
AUTH_USERNAME=myuser AUTH_PASSWORD=mypass uvicorn main:app --reload
```

In Swagger (`/docs`) click **Authorize** and enter the credentials to test endpoints interactively.

## Postman Collection

Import `Travel_Planner.postman_collection.json` into Postman to test all endpoints.

## Business Rules

- Maximum **10 places** per project
- The same artwork cannot be added to the same project twice
- Each place is validated against the Art Institute of Chicago API before saving
- A project **cannot be deleted** if any of its places are marked as visited
- A project is automatically marked as **completed** when all its places are visited
