# EVABOT – HGS AI Employee Assistant

## 1. Project Overview

EVABOT is an AI-powered employee assistant designed for HGSConnect. It aims to help employees access their official employee information and organisational resources through a simple API-driven application.

The initial implementation establishes a backend foundation using Python, FastAPI and PostgreSQL.

The application currently supports API-key-based employee authentication and retrieves employee profile information from a PostgreSQL database.

All employee records used in this development environment are synthetic.

## 2. Week 1 – Engineering Baseline

The first development increment focuses on:

- Setting up the project repository and development environment.
- Building a FastAPI application.
- Creating health-check and employee profile endpoints.
- Implementing API-key-based employee authentication.
- Defining API response contracts using Pydantic.
- Integrating PostgreSQL using SQLAlchemy.
- Managing database schema changes using Alembic.
- Creating synthetic employee records.
- Writing automated API tests.
- Dockerising the application.
- Practising Python debugging using VS Code.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Backend programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation and response contracts |
| Uvicorn | ASGI application server |
| PostgreSQL | Relational database |
| SQLAlchemy | Python ORM and database interaction |
| Alembic | Database schema migrations |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Docker | Application containerisation |
| Docker Compose | Container orchestration |
| uv | Python package and dependency management |
| VS Code | Development and debugging |
| DBeaver | Database management and inspection |

## 4. Project Structure

```text
EVABOT/
├── app/
│   ├── api/
│   │   └── endpoints/
│   │       ├── health.py
│   │       └── profile.py
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   ├── models/
│   │   ├── employee.py
│   │   └── mixins.py
│   ├── schemas/
│   │   └── employee.py
│   ├── database.py
│   └── main.py
├── alembic/
│   ├── versions/
│   └── env.py
├── scripts/
│   └── seed_employees.py
├── tests/
│   ├── test_health.py
│   └── test_profile.py
├── docs/
│   └── debugging-log.md
├── evidence/
│   └── screenshots/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
├── uv.lock
└── README.md
```

## 5. Prerequisites

- Python 3.14 or compatible version.
- uv package manager.
- Docker and Docker Compose.
- Git.
- PostgreSQL (when running the application locally).

## 6. Environment Configuration

Create a `.env` file in the project root.

Example configuration:

```env
EMPLOYEE_API_KEY_EMP001=your-employee-001-key
EMPLOYEE_API_KEY_EMP002=your-employee-002-key

POSTGRES_DB=evabot_db
POSTGRES_USER=evabot_user
POSTGRES_PASSWORD=your-local-password

DATABASE_URL=postgresql+psycopg://evabot_user:your-local-password@localhost:5432/evabot_db
```

Use your own local development credentials.

The `.env` file contains sensitive configuration and must never be committed to Git.

Refer to `.env.example` for the environment variable template.

## 7. Local Development Setup

### Step 1: Clone the repository

```bash
git clone <repository-url>
cd EVABOT
```

### Step 2: Install dependencies

```bash
uv sync
```

### Step 3: Start PostgreSQL

Start the PostgreSQL service using Docker Compose:

```bash
docker compose up -d postgres
```

### Step 4: Apply database migrations

```bash
uv run alembic upgrade head
```

This creates the database tables using the Alembic migration history.

### Step 5: Seed synthetic employee records

```bash
uv run python -m scripts.seed_employees
```

The seed script inserts the synthetic employee records into PostgreSQL.

### Step 6: Start the FastAPI application

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## 8. Database Management

EVABOT uses PostgreSQL for employee data storage and SQLAlchemy for database operations.

### Database schema

The current implementation includes:

**Employees**

Stores employee information, including:

- Employee code
- First and last name
- Email
- Department
- Designation
- Grade
- Country
- Location
- Policy group
- Reporting manager reference
- Active status

The employee model also includes creation, update and soft-deletion tracking fields.

### Database migrations

Alembic is used to manage database schema changes.

Apply existing migrations:

```bash
uv run alembic upgrade head
```

Generate a migration after changing SQLAlchemy models:

```bash
uv run alembic revision --autogenerate -m "describe your change"
```

Check the current migration version:

```bash
uv run alembic current
```

## 9. API Endpoints

### 9.1 Health Check

**Endpoint:** `GET /health`

Checks whether the EVABOT API is running.

Example response:

```json
{
  "status": "healthy",
  "application": "EVABOT",
  "message": "EVABOT API is running successfully"
}
```

### 9.2 Employee Profile

**Endpoint:** `GET /api/v1/me/profile`

Returns the authenticated employee's profile information from PostgreSQL.

**Authentication:** Requires an API key in the `x-api-key` request header.

Example request header:

```text
x-api-key: your-employee-001-key
```

Example response:

```json
{
  "employee_code": "EMP001",
  "first_name": "Alex",
  "last_name": "Morgan",
  "email": "alex@example.com",
  "department": "Engineering",
  "designation": "Software Engineer",
  "grade": "G7",
  "country": "India",
  "location": "Bangalore",
  "policy_group": "INDIA"
}
```

Invalid API keys return:

```json
{
  "detail": "Invalid API key"
}
```

HTTP status: `401 Unauthorized`

## 10. API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Access the documentation at:

`http://127.0.0.1:8000/docs`

Developers can explore the available endpoints, provide authentication headers and execute API requests through the interactive interface.

## 11. Running Automated Tests

Run the test suite using:

```bash
uv run pytest -v
```

### Test Coverage

The current test suite covers:

1. Health-check endpoint.
2. Employee profile retrieval for EMP001.
3. Employee profile retrieval for EMP002.
4. Authentication failure with an invalid API key.

### Latest Test Results

| Metric | Result |
|---|---:|
| Total tests | 4 |
| Passed | 4 |
| Failed | 0 |

All four tests passed during the latest execution.

## 12. Running with Docker

EVABOT uses Docker Compose to run the FastAPI application and PostgreSQL database as separate services.

### Build and start the application

```bash
docker compose up -d --build
```

### Check running containers

```bash
docker compose ps
```

### View application logs

```bash
docker compose logs -f
```

### Stop the application

```bash
docker compose down
```

The PostgreSQL data is stored in a named Docker volume to persist database records across container restarts.

### Docker networking

The API container connects to PostgreSQL using the Docker Compose service name:

```text
postgres:5432
```

For local development, the database connection uses:

```text
localhost:5432
```

The Docker Compose configuration overrides the database URL for the container environment.

The application will be available at:

`http://localhost:8000`

## 13. Debugging

Python debugging was practised using the VS Code Python Debugger.

The debugging exercise focused on employee API-key authentication in:

`app/core/security.py`

Debugging techniques practised:

- Setting breakpoints.
- Inspecting local variables.
- Using Step Over (F10).
- Resuming execution using Continue (F5).
- Understanding conditional execution.
- Tracking employee identification through API-key validation.

### Debugging Result

The debugger successfully identified the employee associated with the supplied API key, and the API request completed with HTTP `200 OK`.

Detailed debugging steps are documented in:

`docs/debugging-log.md`

## 14. Security Considerations

- API keys are stored in environment variables.
- The `.env` file is excluded from Git and Docker build context.
- Synthetic employee information is used for development and testing.
- Invalid API keys are rejected with HTTP `401 Unauthorized`.
- No production employee records, credentials or live HGSConnect endpoints are used in this development environment.

## 15. Development Workflow

EVABOT follows a Git-based development workflow using feature branches and pull requests.

Feature changes are developed separately and submitted for review before merging into the main branch.

The repository is intended to support collaborative development, code reviews and incremental improvements.

## 16. Current Project Status

The Week 1 engineering baseline includes:

- FastAPI application setup.
- Health-check endpoint.
- Database-backed employee profile endpoint.
- API-key-based authentication.
- Pydantic response validation.
- PostgreSQL database integration.
- SQLAlchemy ORM models.
- Alembic database migrations.
- Synthetic employee data.
- Automated API tests.
- Docker containerisation.
- Python debugging exercise.
- Debugging documentation.

Future development increments will build on this backend foundation.