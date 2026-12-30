# EVABOT – Week 1 Debugging Log

## 1. Debugging Exercise: Employee API Authentication

**File:** `app/core/security.py`  
**Function:** `get_current_employee()`  
**Tool:** VS Code Python Debugger

### Objective

Understand how EVABOT validates an employee's API key and identifies the corresponding employee code.

## 2. Debugging Steps

1. Set a breakpoint at the following line:

   `employee_id = employee_keys.get(x_api_key)`

2. Started the FastAPI application using the VS Code Python Debugger.
3. Opened Swagger UI at `/docs`.
4. Sent a GET request to `/api/v1/me/profile` using the API key for EMP001.
5. Execution paused at the breakpoint.
6. Inspected local variables in the Variables panel.

## 3. Variable Inspection

| Variable | Observed Value |
|---|---|
| `x_api_key` | `evabot-emp001-local-key` |
| `employee_id` | `EMP001` |

The `employee_keys.get(x_api_key)` statement retrieved the employee code associated with the supplied API key.

## 4. Execution Flow

- Python looked up the supplied API key in the employee dictionary.
- The matching employee code, `EMP001`, was returned.
- The condition `employee_id is None` evaluated to `False`.
- Python skipped the `HTTPException` block.
- The function returned `EMP001`.
- The profile endpoint used the employee code to retrieve the corresponding employee record from PostgreSQL.

## 5. Debugging Techniques Used

- Breakpoints to pause execution.
- Variables panel to inspect local variables.
- Step Over (F10) to execute code line by line.
- Continue (F5) to resume execution.

## 6. Result

The API request completed successfully.

**HTTP Status:** `200 OK`

### Conclusion

The debugging exercise confirmed that the employee API key validation and employee identification logic worked correctly for EMP001. It also helped demonstrate how execution moves through conditional statements and how local variables can be inspected using the VS Code Python Debugger.

# EVABOT – Week 2 Debugging Log

## 7. Database Migration: Legacy Employee Columns

**Files:**
- `alembic/versions/9f022f4aecc2_add_multi_country_hr_schema.py`
- `alembic/versions/d25fba037fcf_make_legacy_employee_fields_nullable.py`

### Issue

After introducing the new multi-country employee schema, the application encountered database insertion issues because legacy employee columns were still configured as NOT NULL.

The new employee model did not populate these older fields.

### Resolution

Created an additional Alembic migration to make the legacy employee fields nullable while preserving the existing data.

The migration was successfully applied using:

```bash
uv run alembic upgrade head
```

**Result:** Database migration completed successfully.

---

## 8. Employee Reporting-Line Implementation

**Files:**
- `app/models/reporting_line.py`
- `app/repositories/employee_repository.py`

### Requirement

The Employee Profile API needed to return the reporting manager's name instead of an internal database ID.

### Implementation

Introduced a separate `reporting_lines` table containing employee and manager references with effective dates.

Updated the employee repository query to join the reporting-lines table and retrieve the manager's first and last name.

### Verification

The profile API returned:

```json
{
  "employee_code": "EMP001",
  "first_name": "Alex",
  "last_name": "Morgan",
  "reporting_manager": "Taylor Smith"
}
```

**Result:** Reporting manager information was successfully retrieved and displayed as a name.

---

## 9. Synthetic Data Seeding and Duplicate Prevention

**File:** `scripts/seed_employees.py`

### Requirement

The Week 2 database required additional synthetic employees, reporting relationships, policies, policy versions and holidays.

### Implementation

Updated the seed script to check whether records already existed before inserting new ones.

Added duplicate checks for:
- Employees.
- Reporting relationships.
- Policies.
- Policy versions.
- Holidays.

### Result

The seed script supports repeated execution without inserting duplicate records for the same seeded entities.

---

## 10. Holiday Filtering and Pagination

**Files:**
- `app/repositories/holiday_repository.py`
- `app/services/holiday_service.py`
- `app/api/endpoints/holidays.py`

### Requirement

The Holidays API needed to support country, city and date-range filtering, together with pagination.

### Implementation

Added query parameters for:
- Country code.
- City.
- From date.
- To date.
- Limit.
- Offset.

The repository applies the filters directly to the database query and returns the total matching record count.

A left outer join allows country-wide holidays to be returned even when their location is NULL.

### Verification

Tested:
- Country-wide holiday retrieval.
- City-specific holiday retrieval.
- Date-range filtering.
- Pagination across multiple pages.

**Result:** The tested holiday filtering and pagination scenarios worked as expected.

---

## 11. Automated API Testing

**Files:**
- `tests/test_profile.py`
- `tests/test_policies.py`
- `tests/test_holidays.py`
- `tests/test_health.py`

### Requirement

The initial Week 1 test suite needed to be extended to cover the new Week 2 APIs.

### Implementation

Added automated tests for:
- Policies API.
- Holidays API.
- Country and city filtering.
- Date-range filtering.
- Pagination.
- Invalid API keys.
- Missing API keys.
- Invalid input parameters.

### Verification

Executed:

```bash
uv run pytest -v
```

Observed result:

```text
20 passed, 1 warning in 0.69s
```

**Result:** All 20 automated tests passed.

---

## 12. Week 2 Conclusion

The Week 2 development increment extended EVABOT from a basic employee profile API into a multi-country HR API.

The debugging and implementation activities covered database migrations, employee reporting relationships, synthetic data seeding, holiday filtering and automated API testing.

The application successfully passed all 20 automated tests during the recorded test execution.