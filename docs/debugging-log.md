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