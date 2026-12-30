# EVABOT – HGS AI Employee Assistant

## 1. Project Overview

EVABOT is an AI-powered employee assistant designed for HGSConnect. It aims to help employees access employee information and organisational resources through a secure, API-driven application.

The project is being developed as part of the HGS FDE programme.

The backend is built using Python, FastAPI and PostgreSQL, following a modular architecture with separate API, service and repository layers.

The application currently supports:
- API-key-based employee authentication.
- Employee profile retrieval.
- Multi-country HR data management.
- Country-specific policy retrieval and versioning.
- Country-wide and location-specific holiday retrieval.
- Pagination and input validation.

**Data notice:** All employee, policy and holiday records used in this development environment are synthetic demonstration data. They are not official HGS employee records, policies or holiday calendars.

---

## 2. Development Increments

### Week 1 – Engineering Baseline

The first development increment established the backend foundation.

Key activities:
- Created the EVABOT project repository.
- Set up the Python and FastAPI development environment.
- Implemented the health-check endpoint.
- Implemented the employee profile endpoint.
- Introduced API-key-based employee authentication.
- Defined API response contracts using Pydantic.
- Integrated PostgreSQL using SQLAlchemy.
- Introduced Alembic for database migrations.
- Created synthetic employee records.
- Implemented initial automated API tests.
- Dockerised the application.
- Practised Python debugging using the VS Code debugger.

### Week 2 – Multi-Country HR Database and APIs

The second development increment extended EVABOT into a multi-country HR API.

Key activities:

- Designed a synthetic multi-country HR database.
- Introduced country, location, company, department and grade management.
- Implemented grade configurations to validate employee grade assignments.
- Introduced reporting lines to manage employee-manager relationships.
- Implemented country-specific policies and policy versioning.
- Implemented country-wide and location-specific holiday management.
- Developed the Employee Profile, Policies and Holidays APIs.
- Added pagination using limit and offset.
- Implemented country, city and date-based filtering.
- Improved database relationships using foreign keys and constraints.
- Extended automated testing to cover all three APIs.
- Created an ERD, SQL migration documentation, Postman collection and query-performance notes.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Backend programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation and response contracts |
| Uvicorn | ASGI application server |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database interaction |
| Alembic | Database schema migrations |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Docker | Application containerisation |
| Docker Compose | Container orchestration |
| uv | Python dependency management |
| VS Code | Development and debugging |
| DBeaver | Database management and inspection |
| Postman | API testing and collection management |

---

## 4. System Architecture

EVABOT follows a layered architecture:

```text
                API Client
                    |
                    v
             FastAPI Endpoints
                    |
                    v
              Service Layer
                    |
                    v
             Repository Layer
                    |
                    v
                PostgreSQL
```

### Architecture responsibilities

**API Layer**
- Handles incoming HTTP requests.
- Validates request parameters.
- Applies authentication dependencies.
- Returns structured API responses.

**Service Layer**
- Contains application-level business logic.
- Validates and normalises inputs.
- Coordinates repository operations.

**Repository Layer**
- Handles database queries.
- Manages joins, filters and pagination.
- Retrieves the required records from PostgreSQL.

**Database Layer**
- Stores employee and HR information.
- Enforces relationships and data integrity.
- Maintains policy versions and reporting relationships.

---

## 5. Database Design

The Week 2 database consists of 11 core tables.

| Table | Purpose |
|---|---|
| countries | Stores country information |
| locations | Stores office and location information |
| companies | Stores company information |
| departments | Stores company departments |
| grades | Stores employee grade definitions |
| grade_configurations | Defines valid company, department and grade combinations |
| employees | Stores employee information |
| reporting_lines | Maintains employee-manager relationships |
| policies | Stores country-specific policies |
| policy_versions | Maintains effective-dated policy versions |
| holidays | Stores country-wide and location-specific holidays |

### Important database relationships

- Countries have multiple locations, employees, policies and holidays.
- Companies have multiple departments and employees.
- Employees are associated with departments, grades, companies, countries and locations.
- Grade configurations validate employee grade assignments.
- Reporting lines connect employees to their reporting managers.
- Policies can have multiple versions.
- Holidays can be associated with a country or a specific location.

### Reporting lines

Reporting relationships are maintained separately using the `reporting_lines` table.

The table contains:
- Employee ID.
- Manager ID.
- Effective from date.
- Effective to date.

The Employee Profile API retrieves the reporting manager's name rather than exposing the internal manager ID.

### Policy versioning

Policies support multiple versions with effective date ranges.

For example:

| Version | Effective from | Effective to |
|---|---|---|
| 1 | 2026-01-01 | 2026-12-31 |
| 2 | 2027-01-01 | NULL |

The Policies API returns published policy versions applicable to the current date.

### Holiday management

The Holidays API supports:
- Country-wide holidays.
- Location-specific holidays.
- Optional holidays.
- Date-range filtering.
- Country and city filtering.

A NULL `location_id` represents a country-wide holiday.

### Entity Relationship Diagram

The database ERD is available at:

`docs/week-2/ERD.png`

---

## 6. API Endpoints

The application currently exposes the following endpoints.

### 6.1 Health Check

**Endpoint:** `GET /health`

Checks whether the EVABOT application is running.

Example response:

```json
{
  "status": "healthy",
  "application": "EVABOT",
  "message": "EVABOT API is running successfully"
}
```

### 6.2 Employee Profile

**Endpoint:** `GET /api/v1/me/profile`

Returns the authenticated employee's profile information.

**Authentication:** Requires the `x-api-key` request header.

Example request header:

```text
x-api-key: your-employee-api-key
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
  "reporting_manager": "Taylor Smith"
}
```

### 6.3 Policies

**Endpoint:** `GET /api/v1/policies`

Retrieves published policies applicable to the requested country and current date.

Supported query parameters:

| Parameter | Description |
|---|---|
| country_code | Optional country filter |
| limit | Maximum number of records |
| offset | Number of records to skip |

Example:

```text
GET /api/v1/policies?country_code=IN&limit=10&offset=0
```

Example response structure:

```json
{
  "total": 2,
  "limit": 10,
  "offset": 0,
  "items": [
    {
      "policy_code": "ATTEND-001",
      "title": "Sample Attendance Policy",
      "category": "Attendance",
      "country_code": "IN",
      "country_name": "India",
      "version_number": 1,
      "effective_from": "2026-01-01",
      "effective_to": "2026-12-31",
      "content": "Synthetic demonstration policy."
    }
  ]
}
```

### 6.4 Holidays

**Endpoint:** `GET /api/v1/holidays`

Retrieves country-wide and location-specific holiday information.

Supported query parameters:

| Parameter | Description |
|---|---|
| country_code | Country filter |
| city | Optional city filter |
| from_date | Start date of the requested range |
| to_date | End date of the requested range |
| limit | Maximum number of records |
| offset | Number of records to skip |

Example:

```text
GET /api/v1/holidays?country_code=GB&city=London&from_date=2027-01-01&to_date=2027-03-31&limit=10&offset=0
```

Example response:

```json
{
  "total": 1,
  "limit": 10,
  "offset": 0,
  "items": [
    {
      "holiday_name": "Sample London Local Holiday",
      "holiday_date": "2027-03-01",
      "country_code": "GB",
      "country_name": "United Kingdom",
      "city": "London",
      "is_optional": true
    }
  ]
}
```

---

## 7. Authentication and Security

EVABOT currently uses API-key-based employee authentication.

### Authentication implementation

- API keys are configured through environment variables.
- Each API key is mapped to an employee code.
- The authenticated employee's profile is retrieved using the mapped employee code.
- Invalid API keys are rejected with HTTP 401.
- Missing API keys are rejected with HTTP 422.

### Security considerations

- Environment variables are used for sensitive configuration.
- The `.env` file is excluded from Git.
- Synthetic employee information is used for development.
- API responses avoid exposing internal database identifiers unnecessarily.
- No production employee records or live HGSConnect endpoints are used.

---

## 8. Pagination and Data Validation

The Policies and Holidays APIs support pagination using `limit` and `offset`.

Validation rules:

- `limit` must be between 1 and 100.
- `offset` must be zero or greater.
- Invalid date ranges are rejected.
- Country codes are normalised before querying.
- Optional query parameters are validated.

List responses contain:

```json
{
  "total": 0,
  "limit": 10,
  "offset": 0,
  "items": []
}
```

GET operations are read-only and therefore idempotent.

The synthetic data seeder checks for existing records before inserting employees, reporting lines, policies, policy versions and holidays to avoid duplicate seed data.

---

## 9. Database Migrations and Seeding

Alembic manages database schema changes.

Apply migrations:

```bash
uv run alembic upgrade head
```

Check current migration:

```bash
uv run alembic current
```

Generate a new migration:

```bash
uv run alembic revision --autogenerate -m "describe your change"
```

Seed synthetic data:

```bash
uv run python -m scripts.seed_employees
```

The seed script manages synthetic employees, reporting relationships, policies, policy versions and holidays.

---

## 10. API Documentation and Testing

FastAPI provides interactive Swagger documentation.

Access:

```text
http://127.0.0.1:8000/docs
```

The application also has a Postman collection containing requests for the Employee Profile, Policies and Holidays APIs.

Postman collection:

`docs/week-2/postman/EVABOT_Week_2_Postman_Collection.json`

### Running automated tests

Execute:

```bash
uv run pytest -v
```

### Test coverage

The automated test suite covers:

- Health-check endpoint.
- Employee profile retrieval.
- Policies API.
- Holidays API.
- Country filtering.
- City filtering.
- Date-range filtering.
- Pagination.
- Invalid API keys.
- Missing API keys.
- Invalid pagination parameters.
- Invalid holiday date ranges.

### Latest Week 2 test results

| Metric | Result |
|---|---:|
| Total tests | 20 |
| Passed | 20 |
| Failed | 0 |
| Execution time | 0.69 seconds |

All 20 tests passed during the recorded Week 2 test execution.

A Starlette deprecation warning concerning the HTTPX test-client integration was observed. It did not affect the test results.

---

## 11. Query Performance and Optimisation

The database uses indexes and constraints to support frequently executed queries.

Examples include:

- Partial unique indexes on active employee codes and email addresses.
- Indexes on reporting-line employee and manager references.
- A partial unique index for current reporting relationships.
- Composite indexes on holiday country/date and location/date.
- Unique constraints on policy versions.
- Composite foreign-key constraints for employee grade configurations.

### Performance considerations

- Database-side filtering reduces unnecessary data retrieval.
- Joins retrieve related information without repeated database requests.
- Pagination limits response size.
- Input validation prevents excessively large page requests.
- Indexes support common lookup and filtering patterns.

Detailed performance considerations and sample PostgreSQL query-plan commands are documented in:

`docs/week-2/query-performance-notes.md`

---

## 12. Running with Docker

EVABOT uses Docker Compose to run the application and PostgreSQL.

Build and start:

```bash
docker compose up -d --build
```

Check containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop containers:

```bash
docker compose down
```

The API is available at:

```text
http://localhost:8000
```

For local development, PostgreSQL is accessible through `localhost:5432`, while the application container uses the PostgreSQL Compose service name.

---

## 13. Debugging

Python debugging was practised using the VS Code Python Debugger.

Debugging exercises included:

- Setting breakpoints.
- Inspecting local variables.
- Using Step Over (F10).
- Resuming execution using Continue (F5).
- Understanding conditional execution.
- Tracking employee identification through API-key validation.

Week 2 also involved debugging and resolving database migration, data seeding and API implementation issues.

Detailed development troubleshooting is maintained in:

`debugging-log.md`

---

## 14. Development Workflow

EVABOT follows a Git-based development workflow.

The development process includes:

- Creating feature branches.
- Implementing individual features.
- Testing changes locally.
- Reviewing changes before merging.
- Maintaining database migrations.
- Documenting implementation and debugging activities.

---

## 15. Project Structure

The project is organised into application code, database migrations, automated tests, documentation and development evidence.

```text
EVABOT/
│
├── app/
│   ├── api/
│   │   └── endpoints/
│   ├── core/
│   ├── models/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   └── main.py
│
├── alembic/
│   └── versions/
│
├── scripts/
│   └── seed_employees.py
│
├── tests/
│   ├── test_health.py
│   ├── test_profile.py
│   ├── test_policies.py
│   └── test_holidays.py
│
├── docs/
│   └── week-2/
│       ├── ERD.png
│       ├── sql/
│       ├── postman/
│       └── query-performance-notes.md
│
├── evidence/
│   ├── week-1/
│   └── week-2/
│
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── alembic.ini
├── pyproject.toml
├── uv.lock
├── debugging-log.md
└── README.md
```

---

## 16. Current Project Status

### Week 1 – Completed

- FastAPI application setup.
- Health-check endpoint.
- Employee profile endpoint.
- API-key-based authentication.
- Pydantic response validation.
- PostgreSQL integration.
- SQLAlchemy ORM.
- Alembic migrations.
- Synthetic employee data.
- Initial automated tests.
- Docker containerisation.
- Python debugging exercise.

### Week 2 – Completed

- Multi-country HR database design.
- Employee, country, location, company, department and grade models.
- Grade configuration validation.
- Reporting-line implementation.
- Policy management and versioning.
- Holiday management.
- Employee Profile API.
- Policies API.
- Holidays API.
- Pagination and filtering.
- API authentication and validation.
- Idempotent synthetic data seeding.
- Extended automated API tests.
- ERD documentation.
- SQL migration documentation.
- Postman API collection.
- Query-performance notes.
- Week 2 evidence screenshots.

---

## 17. Future Enhancements

Potential future development areas include:

- Integration with an approved employee data source.
- Expanded employee policy coverage.
- More comprehensive country-specific policy handling.
- Improved API observability and structured logging.
- Performance testing with larger datasets.
- Integration of AI-powered employee question answering.
- Source citations and policy-grounded responses.
- Improved authentication and authorisation for enterprise deployment.

---

**Project:** EVABOT – HGS AI Employee Assistant  
**Development:** HGS FDE Programme  
**Current milestone:** Week 2 – Employee Profile & Policy API  
**Backend:** Python, FastAPI and PostgreSQL