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

## Run log

| Date | Build / branch | Cases | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | feature/api-tasks (local, PyCharm) | GET-01 … GET-05 | 5/5 passed | Manual run in Postman |
