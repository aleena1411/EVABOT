# EVABOT – HGS AI Employee Assistant

## 1. Project Overview

EVABOT is an AI-powered employee assistant designed for HGSConnect. It aims to help employees access official employee information and organisational resources through a simple API-driven application.

The initial implementation focuses on establishing a reliable backend foundation using Python and FastAPI.

## 2. Week 1 – Engineering Baseline

The first increment focuses on:

- Setting up the project repository and development environment.
- Building a FastAPI application.
- Creating employee profile and health-check endpoints.
- Implementing API-key-based employee authentication.
- Defining response contracts using Pydantic.
- Writing automated API tests.
- Dockerising the application.
- Practising Python debugging using VS Code.

## 3. Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Backend programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation and response contracts |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Docker | Application containerisation |
| Docker Compose | Container management |
| uv | Python package and dependency management |
| VS Code | Development and debugging |

## 4. Project Structure

EVABOT/
├── app/
│   ├── api/
│   │   └── endpoints/
│   │       ├── health.py
│   │       └── profile.py
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   ├── data/
│   │   └── employees.py
│   ├── schemas/
│   │   └── employee.py
│   └── main.py
├── tests/
│   ├── conftest.py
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
├── pyproject.toml
├── uv.lock
└── README.md


## 5. Local Setup

### Prerequisites

- Python 3.14 or compatible version.
- uv package manager.
- Git.

### Step 1: Clone the repository


git clone <repository-url>
cd EVABOT

### Step 2: Install dependencies


uv sync

### Step 3: Configure environment variables

Create a `.env` file in the project root.

Add the following variables:


EMPLOYEE_API_KEY_EMP001=your-employee-001-key


Note: The `.env` file contains local credentials and should never be committed to Git.

### Step 4: Start the application



uv run uvicorn app.main:app --reload


The API will be available at:

http://127.0.0.1:8000

## 6. API Endpoints

### 6.1 Health Check

**Endpoint:** `GET /health`

Checks whether the EVABOT API is running.

Example response:


{
  "status": "healthy",
  "application": "EVABOT",
  "message": "EVABOT API is running successfully"
}


### 6.2 Employee Profile

**Endpoint:** `GET /api/v1/me/profile`

Returns the authenticated employee's profile information.

**Authentication:** Requires an API key in the `x-api-key` request header.

Example request header:


x-api-key: your-employee-001-key


Example response:

{
  "employee_id": "EMP001",
  "first_name": "Alex",
  "last_name": "Morgan",
  "email": "alex@example.com",
  "department": "Engineering",
  "designation": "Software Engineer",
  "grade": "G7",
  "country": "India",
  "location": "Bangalore",
  "reporting_manager": "Sarah Johnson"
}


Invalid API keys return:


{
  "detail": "Invalid API key"
}


HTTP status: `401 Unauthorized`

## 7. API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Access the documentation at:

http://127.0.0.1:8000/docs

The documentation allows developers to explore endpoints, provide request headers and execute API requests.

## 8. Running Automated Tests

Run the test suite using:

uv run pytest -v


### Test Coverage

The current test suite covers:

1. Health check endpoint.
2. Employee profile retrieval for EMP001.
3. Employee profile retrieval for EMP002.
4. Authentication failure with an invalid API key.

### Latest Test Results

The automated test suite was executed successfully.

| Metric | Result |
|---|---:|
| Total tests | 4 |
| Passed | 4 |
| Failed | 0 |

All health-check, employee-profile and API-key authentication tests passed.

## 9. Running with Docker

EVABOT can also run inside a Docker container.

### Build and start the application


docker compose up --build -d


### Check running containers


docker compose ps


### View application logs


docker compose logs -f


### Stop the application


docker compose down


The application will be available at:

http://localhost:8000

## 10. Debugging

Python debugging was performed using the VS Code Python Debugger.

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

The debugger successfully identified EMP001 using the supplied API key.

The API request completed with HTTP `200 OK`.

Detailed debugging steps are documented in:

`docs/debugging-log.md`

## 11. Security Considerations

- API keys are stored in environment variables.
- The `.env` file is excluded from Git.
- Synthetic employee information is used for development and testing.
- Invalid API keys are rejected with HTTP `401 Unauthorized`.
- No production employee records or credentials should be used in this development environment.

## 12. Current Project Status

The Week 1 engineering baseline includes:

- FastAPI application setup.
- Health-check endpoint.
- Employee profile endpoint.
- API-key-based authentication.
- Pydantic response validation.
- Automated tests.
- Docker containerisation.
- Python debugging exercise.
- Debugging documentation.

## Development Workflow

EVABOT follows a Git-based development workflow using feature branches and pull requests.

All feature changes are developed separately and submitted for review before merging into the main branch.

The next development increments will build on this backend foundation.
