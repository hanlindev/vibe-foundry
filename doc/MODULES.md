# FastAPI Pluggable Modules

This is a **Shadcn-style repository** for framework-specific opinionated modules that can be copied to FastAPI projects, used or customized directly in the projects they are copied to.

Modules are organized under `/fastapi/modules/`. Each module follows the format specified in `MODULE_FORMAT.md`. For Next.js frontend modules, see the Next.js module system (TBD).

---

## Module Categories (FastAPI)

### 🔐 Authentication & Authorization
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `auth-none` | No authentication (default) | None |
| `auth-jwt` | JWT token-based authentication | PyJWT, python-multipart |
| `auth-oauth2` | OAuth2 with Google/GitHub | authlib, httpx |
| `auth-api-key` | Simple API key validation | None |
| `auth-session` | Session-based auth with cookies | itsdangerous |

### 🗄️ Database & Storage
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `db-none` | No database (default) | None |
| `db-sqlite` | SQLite (file-based) | sqlalchemy |
| `db-postgres` | PostgreSQL | asyncpg, sqlalchemy |
| `db-mongodb` | MongoDB | motor, pymongo |
| `db-redis` | Redis cache | redis |

### 🤖 LLM & AI
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `llm-none` | No LLM integration (default) | None |
| `llm-mistral` | Mistral API client | httpx |
| `llm-openai` | OpenAI-compatible API | openai |
| `llm-local` | Local LLM (Ollama/vLLM) | httpx |
| `rag-basic` | Basic RAG pipeline | llm-mistral, vector-* |
| `rag-advanced` | Advanced RAG with metadata | rag-basic |
| `tools-function-calling` | Function calling framework | llm-mistral |

### 🌐 Vector Stores
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `vector-none` | No vector store (default) | None |
| `vector-chroma` | Chroma DB | chromadb |
| `vector-qdrant` | Qdrant | qdrant-client |
| `vector-pinecone` | Pinecone | pinecone-client |
| `vector-weaviate` | Weaviate | weaviate-client |

### 📡 API Features
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `api-cors` | CORS middleware | None |
| `api-rate-limit` | Rate limiting | slowapi |
| `api-websocket` | WebSocket support | None |
| `api-streaming` | SSE/Streaming responses | None |
| `api-versioning` | API version management | None |

### 📊 Monitoring & Observability
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `monitoring-none` | No monitoring (default) | None |
| `monitoring-logging` | Structured logging | structlog |
| `monitoring-metrics` | Prometheus metrics | prometheus-client |
| `monitoring-tracing` | OpenTelemetry tracing | opentelemetry |

### 🔧 Utilities
| Module ID | Description | Dependencies |
|-----------|-------------|--------------|
| `utils-email` | Email service | aiosmtplib |
| `utils-file-upload` | File upload handling | python-multipart |
| `utils-scheduler` | Background tasks | apscheduler |
| `utils-search` | Full-text search | whoosh/elastic |

---

## Module Dependencies

Some modules require others:
- `rag-basic` → `llm-mistral` + any `vector-*` module
- `rag-advanced` → `rag-basic`
- `tools-function-calling` → any `llm-*` module
- `auth-oauth2` → `auth-jwt` (for token management)

---

## Module Directory Structure

Each module follows this structure (see `MODULE_FORMAT.md` for details):

```
fastapi/modules/
└── MODULE_ID/
    ├── __init__.py           # Module exports
    ├── README.md             # **Required** - See MODULE_FORMAT.md
    ├── router.py             # API routes (if applicable)
    ├── service.py            # Business logic
    ├── models.py             # Pydantic schemas
    ├── dependencies.py       # FastAPI dependencies
    ├── config.py             # Module configuration
    └── utils.py              # Helper functions
```

---

## Selection Guidelines

**Minimal Setup (Development):**
- `auth-none`, `db-none`, `llm-mistral`, `api-cors`, `api-streaming`

**Production Ready:**
- Include: `auth-jwt`, `db-postgres`, `monitoring-logging`, `monitoring-metrics`
- Consider: `api-rate-limit`, `utils-scheduler`

**AI Chat Application:**
- `auth-jwt`, `llm-mistral`, `vector-chroma`, `rag-basic`, `api-cors`, `api-streaming`

**API Service:**
- `auth-api-key`, `api-rate-limit`, `monitoring-logging`, `api-versioning`

---

## Adding New Modules

When creating a new module:

1. Create directory under `fastapi/modules/MODULE_ID/`
2. Add `__init__.py` following the standard format
3. Create `README.md` with all required sections (see `MODULE_FORMAT.md`)
4. Add the module to this catalog
5. Ensure the module can be registered via user's FastAPI app

---

## Module Registration

Modules are registered in the user's FastAPI app:

```python
# Example: Registering auth-jwt and llm-mistral modules
from your_project.path.to.modules.auth_jwt import router as auth_router
from your_project.path.to.modules.llm_mistral import router as llm_router

app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(llm_router, prefix="/api/v1/llm", tags=["llm"])
```

Or use auto-registration if the module provides a `register()` function:

```python
from your_project.path.to.modules.auth_jwt import register as register_auth
from your_project.path.to.modules.llm_mistral import register as register_llm

register_auth(app)
register_llm(app)
```
