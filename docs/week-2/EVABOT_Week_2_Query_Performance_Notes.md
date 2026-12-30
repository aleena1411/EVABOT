# EVABOT Week 2 – Query Performance Notes

## 1. Overview

EVABOT uses PostgreSQL with SQLAlchemy. The API follows the flow:

`API endpoint → Service layer → Repository layer → PostgreSQL`

The repository layer builds database queries; the service layer validates and normalises request parameters before calling the repository.

The notes below describe the current synthetic multi-country HR schema and practical considerations for larger datasets.

## 2. Indexes and constraints

The schema uses indexes and unique constraints to support common lookups and protect data integrity.

| Table | Index / constraint | Purpose |
|---|---|---|
| `employees` | Partial unique index on `employee_code` where `deleted_at IS NULL` | Fast employee lookup and prevents duplicate active employee codes |
| `employees` | Partial unique index on `email` where `deleted_at IS NULL` | Fast email lookup and prevents duplicate active email addresses |
| `reporting_lines` | Index on `employee_id` | Finds reporting relationships for an employee |
| `reporting_lines` | Index on `manager_id` | Finds employees reporting to a manager |
| `reporting_lines` | Partial unique index on `employee_id` where `effective_to IS NULL` | Allows at most one current reporting line per employee |
| `holidays` | Composite index on `(country_id, holiday_date)` | Supports country and date-based holiday queries |
| `holidays` | Composite index on `(location_id, holiday_date)` | Supports location and date-based holiday queries |
| `policies` | Unique constraint on `(country_id, policy_code)` | Prevents duplicate policy codes within a country |
| `policy_versions` | Unique constraint on `(policy_id, version_number)` | Prevents duplicate version numbers for a policy |
| `grade_configurations` | Unique constraint on company, department and grade | Prevents duplicate grade configurations |

Foreign keys and composite foreign keys also enforce valid relationships between employees, departments, companies, grades and grade configurations.

## 3. API query patterns

### Employee profile (`GET /api/v1/me/profile`)

The profile repository looks up the authenticated employee using the employee code and joins the related country, department, grade and location records. It also joins `reporting_lines` and the employees table a second time to resolve the manager's name.

This avoids making separate database requests for each profile field. The reporting manager is returned as a readable name, not an internal database ID.

### Policies (`GET /api/v1/policies`)

The policy repository joins policies to countries and policy versions. It filters out soft-deleted records and returns published versions whose effective date range includes the current date. An optional country-code filter narrows the result set.

The query returns a total matching-record count and a paginated result using `LIMIT` and `OFFSET`. Results are ordered by policy code and version number so that the response order is predictable.

### Holidays (`GET /api/v1/holidays`)

The holiday repository joins holidays to countries and uses a left outer join to locations. The outer join is important because a country-wide holiday has a `NULL` location.

Optional filters include country code, city and date range. The repository counts the matching records and applies `LIMIT` and `OFFSET` for pagination. Results are ordered by holiday date.

When a city filter is supplied, the current implementation matches that city; country-wide records with a `NULL` location are not included in that city-filtered result. With no city filter, both country-wide and location-specific records can be returned.

## 4. Pagination

The list endpoints accept `limit` and `offset`.

- `limit` is validated to be between 1 and 100.
- `offset` must be zero or greater.
- The response includes `total`, `limit`, `offset` and `items`.

Pagination limits the number of records returned in one response and helps control response size and application memory use.

For very large datasets, high `OFFSET` values can become increasingly expensive because the database may still need to walk past earlier matching rows. Keyset (cursor) pagination can be considered if this becomes a measured bottleneck. The current assignment implementation uses limit/offset pagination as required.

## 5. Performance and cost considerations

1. **Filter in the database:** Country, city and date filters are applied in SQL rather than retrieving all rows and filtering them in Python.
2. **Select only required fields:** Repository queries should return the fields required by the response schema instead of loading unnecessary columns or entire related objects.
3. **Use joins carefully:** The profile query obtains related information in a single query, reducing repeated database round trips.
4. **Use appropriate indexes:** The indexes listed above support employee, reporting-line, holiday and uniqueness lookups. Indexes should be justified by query patterns because each additional index consumes storage and adds write overhead.
5. **Bound page size:** The maximum page size of 100 prevents clients from requesting an unbounded result set.
6. **Avoid unnecessary data exposure:** API responses contain business fields needed by the client, not internal database identifiers or API keys.
7. **Review query plans:** For production-sized data, use PostgreSQL `EXPLAIN (ANALYZE, BUFFERS)` with representative queries to check index usage, row estimates, execution time and buffer reads. Do not assume an index is beneficial without checking the query plan.
8. **Monitor real workloads:** Track endpoint latency, database query duration, error rates and response sizes. Optimise based on measured bottlenecks rather than adding indexes speculatively.

## 6. Suggested verification queries

Use these in a development or test environment to inspect query plans. Replace example values if needed.

```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT employee_code, first_name, last_name, email
FROM employees
WHERE employee_code = 'EMP001'
  AND deleted_at IS NULL;
```

```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT id, holiday_name, holiday_date, location_id
FROM holidays
WHERE country_id = '<country-uuid>'
  AND holiday_date BETWEEN DATE '2027-01-01' AND DATE '2027-03-31'
  AND deleted_at IS NULL
ORDER BY holiday_date
LIMIT 10 OFFSET 0;
```

Record the actual plans and timings from the target environment before making production performance claims.

## 7. Summary

The current design uses database-side filtering, joins, bounded pagination, foreign-key constraints and targeted indexes to support the three read APIs. Further optimisation should be driven by PostgreSQL query plans and measurements on representative data volumes.
