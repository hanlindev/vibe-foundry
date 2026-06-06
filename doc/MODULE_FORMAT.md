# Module Format Specification

## Overview
Each module in this **Shadcn-style repository** follows a standardized structure to ensure consistency. Modules are framework-specific opinionated components that can be copied to projects, used or customized directly in the projects they are copied to.

---

## 📁 Module Directory Structure

```
fastapi/modules/
├── MODULE_ID/                # kebab-case, e.g., auth-jwt, llm-mistral
│   ├── __init__.py           # Module initialization
│   ├── module.yml           # **Required** - Structured module metadata
│   ├── README.md             # **Required** - Human-readable documentation
│   ├── router.py             # FastAPI router (if API endpoints)
│   ├── service.py            # Business logic
│   ├── models.py             # Pydantic models/schemas
│   ├── dependencies.py       # FastAPI dependencies
│   ├── config.py             # Module-specific configuration
│   └── utils.py              # Helper functions
└── ...
```

```
nextjs/modules/
├── MODULE_ID/                # kebab-case, e.g., chat-ui, auth-jwt
│   ├── module.yml           # **Required** - Structured module metadata
│   ├── README.md             # **Required** - Human-readable documentation
│   ├── components/
│   │   └── ...
│   ├── lib/
│   │   └── ...
│   ├── hooks/
│   │   └── ...
│   ├── types/
│   │   └── ...
│   └── index.ts              # Module exports
└── ...
```

--- 

## 📄 module.yml Format (Required)

Every module **must** include a `module.yml` file with structured metadata. This file is used by AI agents and tooling for module discovery and validation.

### Required Fields

```yaml
# Module identity
id: auth-jwt                    # kebab-case module ID
name: JWT Authentication        # Human-readable name
framework: fastapi             # fastapi | nextjs
category: Authentication        # Category from classification table
status: stable                 # stable | beta | experimental

# Metadata
version: 1.0.0
maintainer: @username           # optional
description: |                # Brief description (1-2 sentences)
  JWT token-based authentication module for FastAPI with token
  generation, validation, and refresh support.

# Dependencies
dependencies:                 # List of package dependencies
  python:                      # Python packages (FastAPI)
    - pyjwt>=2.8.0
    - python-multipart>=0.0.6
  npm: []                      # npm packages (Next.js)

# Configuration
env_vars:                      # Environment variables
  JWT_SECRET_KEY: ""           # Required: Secret key for signing tokens
  JWT_ALGORITHM: "HS256"       # Optional: Algorithm (default: HS256)
  JWT_EXPIRE_MINUTES: 30       # Optional: Token expiry in minutes

# API Information (if applicable)
endpoints:                    # List of API endpoints
  - method: POST
    path: /api/v1/auth/login
    description: Authenticate and receive JWT token
  - method: POST
    path: /api/v1/auth/refresh
    description: Refresh access token

# Module contents
files:                         # Files included in this module
  - __init__.py
  - router.py
  - service.py
  - models.py
  - config.py

# Integration
auto_register: true           # Whether module has auto-register function
router_prefix: /api/v1/auth    # Recommended router prefix
```

### FastAPI module.yml Example

```yaml
id: api-cors
name: CORS Middleware
framework: fastapi
category: API
status: stable
version: 1.0.0
description: Configurable CORS middleware for FastAPI applications.

dependencies:
  python: []
  npm: []

env_vars:
  CORS_ORIGINS: "http://localhost:3000,http://localhost:8080"
  CORS_ALLOW_METHODS: "GET,POST,PUT,DELETE"
  CORS_ALLOW_HEADERS: "*"
  CORS_ALLOW_CREDENTIALS: "true"

endpoints: []

files:
  - __init__.py
  - router.py
  - config.py

auto_register: true
router_prefix: null
```

### Next.js module.yml Example

```yaml
id: chat-ui
name: Chat UI Components
framework: nextjs
category: LLM
status: stable
version: 1.0.0
description: Pre-built chat interface components for Next.js with streaming support.

dependencies:
  python: []
  npm:
    - react-markdown>=9.0.0
    - highlight.js>=11.0.0

env_vars: {}

endpoints: []

files:
  - components/ChatContainer.tsx
  - components/MessageBubble.tsx
  - hooks/useChatStream.ts
  - types/chat.ts
  - index.ts

auto_register: false
router_prefix: null
```

---

## 📄 README.md Format (Required)

Every module **must** include a `README.md` with human-readable documentation. Unlike `module.yml` which contains structured metadata, the README.md focuses on usage, examples, and detailed explanations.

### Recommended Sections

#### 1. Overview
```markdown
# Module: MODULE_ID

JWT token-based authentication for FastAPI applications.
```

#### 2. Features
```markdown
## Features

- Token generation and validation
- Configurable expiry and algorithms
- Token refresh support
- Role-based access control (optional)
```

#### 3. Quick Start
```markdown
## Quick Start

### Install dependencies
```bash
uv add pyjwt python-multipart
```

### Register the module
```python
from your_project.modules.auth_jwt import router as auth_router

app.include_router(auth_router, prefix="/api/v1/auth")
```
```

#### 4. Usage
```markdown
## Usage

### Basic authentication

```python
from your_project.modules.auth_jwt.service import create_access_token, verify_token

# Create a token for user
token = create_access_token(data={"sub": "username"})

# Verify a token
user = verify_token(token)
```

### Configuration

Set environment variables:

```bash
JWT_SECRET_KEY=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=30
```
```

#### 5. API Reference (if applicable)
```markdown
## API Reference

### POST /api/v1/auth/login

Authenticate with username/password and receive a JWT token.

**Request:**
```json
{
  "username": "string",
  "password": "string"
}
```

**Response:**
```json
{
  "access_token": "string",
  "token_type": "bearer"
}
```
```

#### 6. Examples
```markdown
## Examples

### Full integration example

```python
from fastapi import FastAPI, Depends
from your_project.modules.auth_jwt import router as auth_router
from your_project.modules.auth_jwt.dependencies import get_current_user

app = FastAPI()
app.include_router(auth_router)

@app.get("/api/v1/protected")
async def protected_route(user = Depends(get_current_user)):
    return {"message": f"Hello {user.username}"}
```

### Custom token expiry

```python
from your_project.modules.auth_jwt.config import Settings

settings = Settings(
    access_token_expire_minutes=60,
    refresh_token_expire_days=7
)
```
```

#### 7. Testing
```markdown
## Testing

Run module tests:

```bash
pytest tests/modules/auth_jwt/
```

Or test manually:

```bash
# Get a token
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test"}'

# Use the token
curl http://localhost:8000/api/v1/protected \
  -H "Authorization: Bearer YOUR_TOKEN"
```
```

---

## ✅ module.yml Template

Copy this template for new `module.yml` files:

```yaml
id: {{MODULE_ID}}
name: {{Human-readable name}}
framework: {{fastapi|nextjs}}
category: {{Category}}
status: {{stable|beta|experimental}}
version: 1.0.0
description: |
  {{Brief description of module purpose}}

dependencies:
  python: {{Python dependencies or []}}
  npm: {{npm dependencies or []}}

env_vars: {{Environment variables or {}}}

endpoints: {{Endpoint list or []}}

files: {{File list}}

auto_register: {{true|false}}
router_prefix: {{prefix|null}}
```

---

## ✅ README.md Template

Copy this template for new `README.md` files:

```markdown
# Module: {{MODULE_ID}}

{{One-line description}}

---

## Features

- {{Feature 1}}
- {{Feature 2}}
- {{Feature 3}}

---

## Quick Start

### Install dependencies
```bash
{{uv add or pnpm add commands}}
```

### Register the module
```{{python|typescript}}
{{Registration code}}
```

---

## Usage

{{Usage examples}}

---

## API Reference (if applicable)

{{Endpoint documentation}}

---

## Examples

{{Advanced usage examples}}

---

## Testing

{{Test instructions}}
```

---

## 🏷️ Module Metadata Standards

### Module ID Format
- **Format**: kebab-case
- **Pattern**: `category-subcategory` or `feature-name`
- **Examples**: `auth-jwt`, `db-postgres`, `llm-mistral`, `vector-chroma`

### Category Classification
| Category | Prefix | Description |
|----------|--------|-------------|
| Authentication | `auth-*` | Authentication and authorization |
| Database | `db-*` | Database connectors |
| Vector Store | `vector-*` | Vector database integrations |
| LLM | `llm-*` | Large Language Model integrations |
| RAG | `rag-*` | Retrieval-Augmented Generation |
| API | `api-*` | API features and middleware |
| Monitoring | `monitoring-*` | Observability and logging |
| Utilities | `utils-*` | Utility functions and services |

---

## 📝 Module __init__.py Format (FastAPI)

Each FastAPI module's `__init__.py` should expose:

```python
"""
MODULE_ID - Brief description

Part of vibe-foundry
"""

from .router import router as MODULE_ID_router
from .service import MainService as MODULE_ID_Service
from .config import Settings as MODULE_ID_Settings

__all__ = ["MODULE_ID_router", "MODULE_ID_Service", "MODULE_ID_Settings"]

# Optional: Auto-registration hook
def register(app):
    """Auto-register this module with a FastAPI app."""
    app.include_router(MODULE_ID_router)
```

---

## ✅ Module Checklist

Before committing a module:

- [ ] `module.yml` exists with all required fields (id, name, framework, category, status, version, description, dependencies, env_vars, endpoints, files)
- [ ] `README.md` exists with human-readable documentation
- [ ] Module ID follows kebab-case convention
- [ ] Category is correctly classified
- [ ] All dependencies are documented in `module.yml`
- [ ] Usage examples are provided in `README.md`
- [ ] Environment variables are documented in `module.yml` (if any)
- [ ] API endpoints are documented in `module.yml` (if any)
- [ ] Files list in `module.yml` matches actual module contents
- [ ] `__init__.py` follows the standard format
- [ ] Module is tested
- [ ] Module does not break existing functionality
