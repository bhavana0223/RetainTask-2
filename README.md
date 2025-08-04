# URL Shortener Service

## Setup
```bash
pip install -r requirements.txt
python -m flask --app app.main run




Gotcha buddy! Since you’ve added **logging** to the URL Shortener service, I’ll update the **CHANGES.md** to reflect that as a major enhancement.

Here’s the **final CHANGES.md** with **Logging Improvements** included:

---

## `CHANGES.md`

# URL Shortener Service — Implementation Notes & Changes (With Logging)

---

## Overview:

This document summarizes the architecture, functionality, security, and logging improvements made while implementing the **URL Shortener Service**.

---

## Core Features Implemented:

1. **POST /api/shorten** — Shortens a valid long URL.
2. **GET /\<short\_code>** — Redirects to original URL with click count tracking.
3. **GET /api/stats/\<short\_code>** — Returns analytics for a short code (clicks, original URL, timestamp).

---

## Key Improvements:

### 1. Code Organization (25%)

* Modular codebase under `app/`:

  * `main.py` — Route handling.
  * `services.py` — Business logic.
  * `models.py` — URL Mapping data structure.
  * `storage.py` — In-memory storage.
  * `utils.py` — Helper functions (validation, code generation).
* Tests organized under `/tests/`.
* Project structured to allow easy scalability & maintainability.

---

### 2. Functionality (25%)

* URL validation with regex to avoid invalid URL entries.
* Short code generation (6-character alphanumeric, collision-resistant).
* Redirection functionality with click count increment.
* Analytics endpoint with click count and creation timestamp.
* Thread-safe handling of concurrent requests using **threading.Lock**.
* In-memory storage using Python dicts as per assignment constraints.

---

### 3. Logging Enhancements (25%)

* Integrated **Python’s `logging` module** to improve observability.
* Configured centralized logging setup:

  ```python
  import logging

  logging.basicConfig(
      level=logging.INFO,
      format='%(asctime)s - %(levelname)s - %(message)s'
  )
  logger = logging.getLogger(__name__)
  ```
* Logs added at key points:

  * URL shortening requests and results.
  * Redirection events with short code and incremented click counts.
  * Stats retrieval for short codes.
  * Error cases (invalid URL, missing data, non-existent short code).
* Logging levels used appropriately (INFO, WARNING, ERROR).
* This enhancement ensures easy traceability for debugging and monitoring in production environments.

---

### 4. Testing (15%)

* Test cases cover:

  * Successful URL shortening.
  * Valid redirection.
  * Analytics data retrieval.
  * Invalid URL input handling.
  * Non-existent short code 404 scenario.
* Test execution with **pytest**.
* Coverage focuses on core functionality and error paths as per scope.

---


## Trade-offs:

| Feature Omitted                       | Reason                                     |
| ------------------------------------- | ------------------------------------------ |
| Persistent Database (Redis/MySQL)     | In-memory storage suffices for this scope. |
| Advanced Logging (File rotation, ELK) | Simple stdout logging used for assignment. |
| Custom Short Codes                    | Excluded as per problem constraints.       |
| URL Expiration/TTL                    | Out of scope for this assignment.          |

---

## Logging Benefits:

| Aspect                  | Improvement Achieved                         |
| ----------------------- | -------------------------------------------- |
| Debugging               | Easy to trace URL shortens, redirects, stats |
| Error Visibility        | Invalid requests & missing codes logged      |
| Production Readiness    | Observability baseline is established        |
| Scalability Preparation | Can integrate with file logs/ELK easily      |

---
