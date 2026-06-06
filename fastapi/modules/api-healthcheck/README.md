# Module: api-healthcheck

A simple healthcheck endpoint for FastAPI applications.

---

## Features

- Single `/health` endpoint for service verification
- Customizable JSON response via Pydantic model
- Auto-registration support
- No external dependencies beyond FastAPI

---

## Quick Start

### Install dependencies
```bash
uv add fastapi>=0.109.0
```

### Register the module
```python
from fastapi import FastAPI
from your_project.modules.api_healthcheck import register

app = FastAPI()
register(app)
```

Or manually include the router:
```python
from fastapi import FastAPI
from your_project.modules.api_healthcheck import api_healthcheck_router

app = FastAPI()
app.include_router(api_healthcheck_router, prefix="/health")
```

---

## Usage

### Default response

The default response returns:
```json
{
  "status": "ok",
  "version": "1.0.0"
}
```

### Customize the response

Create your own response model by subclassing `HealthResponse`:

```python
from your_project.modules.api_healthcheck.models import HealthResponse

class MyHealthResponse(HealthResponse):
    status: str = "healthy"
    version: str = "2.0.0"
    timestamp: str = "2024-01-01T00:00:00Z"
```

Then override the router's endpoint or use FastAPI dependency injection:

```python
from fastapi import APIRouter, Depends
from your_project.modules.api_healthcheck.models import MyHealthResponse

router = APIRouter()

@router.get("/health", response_model=MyHealthResponse)
async def custom_healthcheck():
    return MyHealthResponse()
```

---

## API Reference

### GET /health

Returns the healthcheck response.

**Response (default):**
```json
{
  "status": "ok",
  "version": "1.0.0"
}
```

---

## Examples

### Full customization example

```python
from fastapi import FastAPI
from pydantic import BaseModel

class AppHealthResponse(BaseModel):
    """Custom health response with build info."""
    status: str = "healthy"
    version: str = "1.0.0"
    build_id: str = "abc123"
    environment: str = "production"

app = FastAPI()

@app.get("/health", response_model=AppHealthResponse)
async def healthcheck():
    return AppHealthResponse()
```

---

## Testing

Test the endpoint:

```bash
# With default response
curl http://localhost:8000/health

# Expected response
{"status":"ok","version":"1.0.0"}
```

Run with your FastAPI app:
```bash
uv run uvicorn your_project.main:app --reload
```
