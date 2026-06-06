# Module Format Specification

## Overview
Each module in this **Shadcn-style repository** follows a standardized structure to ensure consistency. Modules are framework-specific opinionated components that can be copied to projects, used or customized directly in the projects they are copied to.

---

## 📁 Module Directory Structure

```
fastapi/modules/
├── MODULE_ID/                # kebab-case, e.g., auth-jwt, llm-mistral
│   ├── __init__.py           # Module initialization
│   ├── README.md             # **Required** - Module documentation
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
├── MODULE_ID/                # kebab-case, e.g., auth-jwt, chat-ui
│   ├── README.md             # **Required** - Module documentation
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

## 📄 README.md Format (Required)

Every module **must** include a `README.md` with the following sections:

### 1. Metadata
```markdown
# Module: MODULE_ID

**Framework**: fastapi | nextjs
**Category**: Category Name (Auth, Database, LLM, etc.)
**Status**: stable | beta | experimental
**Maintainer**: @username (optional)
```

### 2. Description
```markdown
## Description

Brief explanation of what this module provides.

- Feature 1
- Feature 2
- Feature 3
```

### 3. Dependencies
```markdown
## Dependencies

### Python Packages (FastAPI)
```
package1>=1.0.0
package2>=2.0.0
```

### npm Packages (Next.js)
```bash
npm install package1 package2
```

### Environment Variables
```bash
MODULE_VARIABLE=default_value
ANOTHER_VAR=default_value
```
```

### 4. Installation
```markdown
## Installation

### FastAPI
```bash
# Copy module from repository to your project
cp -r vibe-foundry/fastapi/modules/MODULE_ID/ YOUR_PROJECT/path/to/modules/MODULE_ID/

# Install dependencies
uv add package1 package2

# Register module in your FastAPI app
from your_project.path.to.modules.MODULE_ID import router as MODULE_ID_router
app.include_router(MODULE_ID_router, prefix="/api/v1/MODULE_ID")
```

### Next.js
```bash
# Copy module from repository to your project
cp -r vibe-foundry/nextjs/modules/MODULE_ID/ YOUR_PROJECT/path/to/modules/MODULE_ID/

# Install dependencies
pnpm add package1 package2

# Import in your component
import { Component } from 'your-project/path/to/modules/MODULE_ID'
```
```

### 5. Usage
```markdown
## Usage

### Basic Example

```python
# FastAPI example
from your_project.path.to.modules.MODULE_ID.service import some_function

result = some_function(param1, param2)
```

```typescript
// Next.js example
import { useModuleHook } from 'your-project/path/to/modules/MODULE_ID/hooks'

const { data } = useModuleHook()
```

### Configuration

```python
# In your FastAPI app
from your_project.path.to.modules.MODULE_ID.config import Settings

settings = Settings()
```
```

### 6. API Endpoints (if applicable)
```markdown
## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/MODULE_ID/action` | Does something |
| GET | `/api/v1/MODULE_ID/items` | Lists items |
```

### 7. Examples
```markdown
## Examples

### Minimal Setup
```python
# In your FastAPI main.py
from your_project.path.to.modules.MODULE_ID import create_router

app.include_router(create_router())
```

### Advanced Usage
```python
# Custom configuration
from your_project.path.to.modules.MODULE_ID import CustomService

service = CustomService(custom_param=True)
```
```

### 8. Testing
```markdown
## Testing

### Unit Tests
```bash
# FastAPI - run from your project
pytest path/to/tests/modules/MODULE_ID/test_service.py

# Next.js - run from your project
pnpm test MODULE_ID
```

### Test Coverage
- [ ] Service layer
- [ ] API endpoints
- [ ] Error handling
- [ ] Edge cases
```

---

## ✅ README.md Template

Copy this template for new modules:

```markdown
# Module: {{MODULE_ID}}

**Framework**: {{fastapi|nextjs}}
**Category**: {{Category}}
**Status**: {{stable|beta|experimental}}

---

## Description

{{Brief description of module purpose}}

## Dependencies

### {{Python|npm}} Packages
{{List of dependencies}}

### Environment Variables
{{Environment variables if any}}

---

## Installation

{{Framework-specific installation instructions}}

---

## Usage

{{Code examples}}

---

## API Endpoints (if applicable)

{{Endpoint table}}

---

## Examples

{{Usage examples}}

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

- [ ] `README.md` exists with all required sections
- [ ] Module ID follows kebab-case convention
- [ ] Category is correctly classified
- [ ] All dependencies are documented
- [ ] Installation instructions are clear
- [ ] Usage examples are provided
- [ ] Environment variables are documented (if any)
- [ ] API endpoints are documented (if any)
- [ ] __init__.py follows the standard format
- [ ] Module is tested
- [ ] Module does not break existing functionality
