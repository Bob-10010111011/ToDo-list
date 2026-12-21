# Test Cases — ToDo API

Manual test cases for the ToDo JSON API. Each pytest API test should reference the case ID it automates.

**Priority:** High — core function / security; Medium — important but not blocking; Low — cosmetic / edge.

**Common preconditions (unless stated otherwise):**
- App is running locally at `http://127.0.0.1:5000`
- Requests are sent from Postman
- "Valid session cookie" = `session` cookie copied from browser DevTools after logging in

---

## GET /api/tasks

Jira: TD-4 — Create GET /api/tasks endpoint

| ID | Title | Preconditions | Steps | Expected result | Priority |
|---|---|---|---|---|---|
| GET-01 | Authorized user with tasks gets own task list | User A is logged in and has ≥1 task; user B has tasks too | 1. Send `GET /api/tasks` with user A's valid session cookie | `200 OK`; body is a JSON array with only user A's tasks; each item has `id`, `text`, `done` | High |
| GET-02 | Authorized user without tasks gets empty list | User B is logged in and has no tasks | 1. Send `GET /api/tasks` with user B's valid session cookie | `200 OK`; body is `[]` | High |
| GET-03 | Request without session cookie is rejected | — | 1. Disable *Automatically follow redirects* in Postman Settings<br>2. Send `GET /api/tasks` without the `Cookie` header | `302 Found`; `Location` header points to the login page; no task data in the response | High |
| GET-04 | Request with invalid session cookie is rejected | — | 1. Disable *Automatically follow redirects*<br>2. Send `GET /api/tasks` with a modified session cookie (one character changed / garbage value) | `302 Found` to the login page, same as GET-03; no task data in the response | High |
| GET-05 | Response has JSON content type | User is logged in | 1. Send `GET /api/tasks` with a valid session cookie<br>2. Check response headers | `Content-Type: application/json` | Medium |

> Note (GET-03, GET-04): current behavior is a redirect to the HTML login page. Planned change: API should return `401 Unauthorized` with a JSON error instead. Update these cases when that is implemented.

---
## POST /api/tasks

Jira: TD-5 — Create POST /api/tasks endpoint

| ID | Title | Preconditions | Steps | Expected result | Priority |
|---|---|---|---|---|---|
| POST-01 | Logged-in user creates a task with valid text | User A is logged in | 1. Send `POST /api/tasks` with A's session cookie, `Content-Type: application/json`, body `{"text": "Buy milk"}` | `201 CREATED`; body is a JSON object of the new task with `id`, `text` = "Buy milk", `done` = false | High |
| POST-02 | Created task appears in the user's list | User A is logged in | 1. Create a task as in POST-01, save `id`<br>2. Send `GET /api/tasks` with A's cookie | GET `200 OK`; list contains the task with the saved `id` and the same `text` | High |
| POST-03 | Two created tasks get different ids | User A is logged in | 1. Send POST with `{"text": "A"}`<br>2. Send POST with `{"text": "B"}` | Both `201 CREATED`; `id` values are different | High |
| POST-04 | Task of user A is not visible to user B | Users A and B exist | 1. Create a task as user A, save `id`<br>2. Send `GET /api/tasks` with B's cookie | B's list does not contain the task with the saved `id` | High |
| POST-05 | Request without session redirects to login | — | 1. Disable *Automatically follow redirects* in Postman Settings<br>2. Send `POST /api/tasks` with valid body, without the `Cookie` header | `302 Found`; `Location` points to the login page; task not created | High |
| POST-06 | Request with invalid session cookie redirects to login | — | 1. Disable *Automatically follow redirects*<br>2. Send `POST /api/tasks` with a modified session cookie (one character changed / garbage value) | `302 Found` to the login page; task not created | High |
| POST-07 | Empty text is rejected | User A is logged in | 1. Send POST with body `{"text": ""}` | `400 BAD REQUEST`; error message in body; task not created | High |
| POST-08 | Whitespace-only text is rejected | User A is logged in | 1. Send POST with body `{"text": "   "}` | `400 BAD REQUEST`; task not created | Medium |
| POST-09 | Missing `text` field is rejected | User A is logged in | 1. Send POST with body `{}` | `400 BAD REQUEST`; task not created | High |
| POST-10 | Wrong type of `text` is rejected | User A is logged in | 1. Send POST with body `{"text": 123}` | `400 BAD REQUEST`; task not created | Medium |
| POST-11 | Non-JSON body is rejected | User A is logged in | 1. Send POST with `Content-Type: text/plain`, body `Buy milk` | `415 UNSUPPORTED MEDIA TYPE`; task not created | High |
| POST-12 | Response has JSON content type | User A is logged in | 1. Send a valid POST as in POST-01<br>2. Check response headers | `Content-Type: application/json` | Medium |
| POST-13 | Non-object JSON body is rejected | User A is logged in | 1. Send POST with `Content-Type: application/json`, body `["Buy milk"]` | `400 BAD REQUEST`; error message in body; task not created | High |

**Notes**
- "Task not created" is verified with `GET /api/tasks`: the list doesn't change.
- POST-05/06: for an API, `401` would be correct; current `302` is known behavior (separate ticket).

---
## DELETE /api/tasks/\<id\>

Jira: TD-7 — Create DELETE /api/tasks endpoint

| ID | Title | Preconditions | Steps | Expected result | Priority |
|---|---|---|---|---|---|
| DELETE-01 | User deletes own task | User A is logged in and has a task | 1. Send `DELETE /api/tasks/<id>` with A's session cookie and the `id` of A's task | `200 OK`; body is `{"info": "task has been deleted"}` | High |
| DELETE-02 | Deleted task is removed from the database | User A is logged in and has a task | 1. Delete the task as in DELETE-01<br>2. Look up the task by `id` in the `tasks` table | No row with this `id` | High |
| DELETE-03 | Repeated delete of the same task returns 404 | User A is logged in and has a task | 1. Delete the task as in DELETE-01<br>2. Send the same request again | First request: `200 OK`; second request: `404 NOT FOUND`, body is `{"error": "Not Found"}` | Medium |
| DELETE-04 | Non-existent id returns 404 | User A is logged in; no task with id `99999` | 1. Send `DELETE /api/tasks/99999` with A's session cookie | `404 NOT FOUND`; body is `{"error": "Not Found"}` | High |
| DELETE-05 | User cannot delete another user's task | User A is logged in; user B has a task | 1. Send `DELETE /api/tasks/<id>` with A's session cookie and the `id` of B's task<br>2. Look up the task by `id` in the `tasks` table | `404 NOT FOUND`; body is the same as in DELETE-04; B's task is still in the database | High |
| DELETE-06 | Request without id is rejected | User A is logged in | 1. Send `DELETE /api/tasks` with A's session cookie | `405 METHOD NOT ALLOWED` | Medium |
| DELETE-07 | Non-integer id returns 404 | User A is logged in | 1. Send `DELETE /api/tasks/abc` with A's session cookie | `404 NOT FOUND` | Medium |
| DELETE-08 | Request without session redirects to login | User A has a task | 1. Disable *Automatically follow redirects* in Postman Settings<br>2. Send `DELETE /api/tasks/<id>` with the `id` of A's task, without the `Cookie` header | `302 Found`; `Location` points to the login page; task is still in the database | High |

**Notes**
- Database state is checked directly in the `tasks` table (DataGrip).
- DELETE-06/07: the error comes from Flask routing, so the body is HTML, not JSON.
- DELETE-08: for an API, `401` would be correct; current `302` is known behavior (separate ticket).

## Run log

| Date | Build / branch | Cases | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | feature/api-tasks (local, PyCharm) | GET-01 … GET-05 | 5/5 passed | Manual run in Postman |
| 2026-12-20 | feature/api-tasks (local, PyCharm) | POST-01 … POST-13 | 13/13 passed | Manual run in Postman |
| 2026-12-21 | feature/api-tasks (local, PyCharm) | DELETE-01 … DELETE-08 | 8/8 passed | Manual run in Postman, DB checked in DataGrip |
