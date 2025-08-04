# URL Shortener Service - Implementation Notes

## Overview

This is a complete implementation of a URL shortening service similar to bit.ly, built using Flask and Python.

## Architecture Decisions

### **Modular Design**

- **`app/main.py`** - Flask routes and request handling
- **`app/services.py`** - Business logic for URL operations
- **`app/models.py`** - Data structures (URLMapping class)
- **`app/storage.py`** - In-memory storage (as requested)
- **`app/utils.py`** - Helper functions (validation, code generation)

### **Key Implementation Choices**

1. **Concurrency Handling**: Used `threading.Lock()` to ensure thread-safe operations on shared storage
2. **URL Validation**: Implemented regex-based validation to ensure valid URLs before shortening
3. **Short Code Generation**: 6-character alphanumeric codes using `random.choices()`
4. **Collision Handling**: Regenerate codes if collision detected (extremely rare with 6 chars)
5. **Error Handling**: Comprehensive try-catch blocks with proper HTTP status codes
6. **Logging**: Structured logging for debugging and monitoring

### **API Design**

- **POST /api/shorten** - Create short URL
- **GET /<short_code>** - Redirect to original URL (with click tracking)
- **GET /api/stats/<short_code>** - Get analytics
- **GET /** - Health check endpoint

### **Testing Strategy**

Implemented 5 comprehensive tests covering:

- Health check functionality
- Complete shorten → redirect flow
- Invalid URL handling
- Analytics endpoint
- 404 error cases

### **Production Considerations**

- Thread-safe implementation ready for concurrent users
- Proper error handling and HTTP status codes
- Structured logging for monitoring
- Clean separation of concerns for maintainability

## Dependencies

- **Flask 2.3.2** - Web framework
- **pytest** - Testing framework

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
python -m flask --app app.main run

# Run tests
pytest -v
================================== test session starts ==================================
platform win32 -- Python 3.8.8, pytest-6.2.3, py-1.10.0, pluggy-0.13.1 -- C:\Users\BHAVANA\anaconda3\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\BHAVANA\Downloads\url-shortener1\url-shortener1
plugins: anyio-2.2.0
collected 5 items

tests/test_shortener.py::test_health_check PASSED                                  [ 20%]
tests/test_shortener.py::test_shorten_and_redirect PASSED                          [ 40%]
tests/test_shortener.py::test_invalid_url PASSED                                   [ 60%]
tests/test_shortener.py::test_analytics_endpoint PASSED                            [ 80%]
tests/test_shortener.py::test_nonexistent_short_code PASSED                        [100%]

=================================== warnings summary ====================================
..\..\..\anaconda3\lib\site-packages\pyreadline\py3k_compat.py:8
  C:\Users\BHAVANA\anaconda3\lib\site-packages\pyreadline\py3k_compat.py:8: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.9 it will stop working
    return isinstance(x, collections.Callable)

-- Docs: https://docs.pytest.org/en/stable/warnings.html
============================= 5 passed, 1 warning in 0.40s ==============================
PS C:\Users\BHAVANA\Downloads\url-shortener1\url-shortener1>
```
