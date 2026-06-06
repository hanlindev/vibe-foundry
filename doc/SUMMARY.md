# Template Summary

## Quick Reference for AI Agents

### What This Is
A **Shadcn-style repository** for framework-specific opinionated modules that can be copied to projects, used or customized directly in the projects they are copied to.

A module collection for rapidly building AI applications with:
- **Backend**: FastAPI (Python 3.12+)
- **Frontend**: Next.js 14+ with TypeScript

---

## 📁 Module Repository Structure

```
vibe-foundry/
├── fastapi/              # FastAPI modules
│   └── modules/
│       ├── auth-jwt/
│       │   ├── __init__.py
│       │   └── README.md
│       └── ...
├── nextjs/               # Next.js modules
│   └── modules/
│       └── ...
└── doc/
    ├── PRD.md
    ├── MODULES.md
    ├── MODULE_FORMAT.md
    ├── AGENT_PROMPT.md
    └── SUMMARY.md
```

---

## ⚠️ Prerequisites

**FastAPI Modules:** User must have an existing FastAPI project before copying modules.

Initialize a FastAPI project first:
```bash
# Create project
uv init
uv add fastapi uvicorn

# Create main.py
cat > main.py << 'EOF'
from fastapi import FastAPI
app = FastAPI()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
EOF
```

**Next.js Modules:** User must have an existing Next.js project.

---

## 🚀 Getting Started (For AI Agents)

### Read These Files in Order:
1. **AGENT_PROMPT.md** - Step-by-step module selection instructions
2. **MODULES.md** - Available FastAPI modules and dependencies
3. **MODULE_FORMAT.md** - Module directory structure and README format
4. **PRD.md** - Full project requirements (optional, user-provided)

### Copy Modules Command:
```bash
# Copy specific FastAPI module to your project
cp -r vibe-foundry/fastapi/modules/MODULE_ID/ my-project/path/to/modules/MODULE_ID/
```

---

## 🧩 Available Modules

| Category | Default | FastAPI Options |
|----------|---------|-----------------|
| Auth | `auth-none` | jwt, oauth2, api-key, session |
| Database | `db-none` | sqlite, postgres, mongodb, redis |
| LLM | `llm-none` | mistral, openai, local, rag-basic, rag-advanced, tools |
| Vector | `vector-none` | chroma, qdrant, pinecone, weaviate |
| API | `api-cors` | rate-limit, websocket, streaming, versioning |
| Monitoring | `monitoring-none` | logging, metrics, tracing |
| Utilities | none | email, file-upload, scheduler, search |

---

## 🎯 User Interaction Flow

```
AI Agent
   │
   ▼
Ask for PRD document ──────────────────┐
   │                                      │
   ▼                                      ▼
With PRD            Without PRD
   │                      │
   ▼                      ▼
Analyze → Suggest modules
   │
   ▼
Present module selection (from MODULES.md)
   │
   ▼
User selects modules
   │
   ▼
Copy modules to project
   │
   ▼
Validate + deliver
```

---

## ✅ Key Principles

**Module collection characteristics:**
- ✅ Copy-paste ready modules
- ✅ Framework-specific (FastAPI/Next.js)
- ✅ Opinionated but customizable
- ✅ Self-documented with README.md
- ✅ Standardized structure

---

## 📋 Key Files

| File | Purpose | For AI Agent? |
|------|---------|---------------|
| `fastapi/modules/` | FastAPI module collection | ✅ Read |
| `nextjs/modules/` | Next.js module collection | ✅ Read |
| `AGENT_PROMPT.md` | Module selection instructions | ✅ **Required** |
| `MODULES.md` | Module catalog | ✅ **Required** |
| `MODULE_FORMAT.md` | Module format spec | ✅ **Required** |

---

## 💡 Pro Tips

1. **Always ask for PRD first** - It contains the requirements
2. **Present module options** - Use the exact format from AGENT_PROMPT.md
3. **Start minimal** - Add modules as needed, not all at once
4. **Follow module format** - Every module needs a README.md
5. **Copy, don't reference** - Modules should be copied to projects, not referenced

---

## 🔗 Resources

- **Full PRD**: `doc/PRD.md`
- **Module Catalog**: `doc/MODULES.md`
- **Module Format**: `doc/MODULE_FORMAT.md`
- **Agent Instructions**: `doc/AGENT_PROMPT.md`
- **Repository Path**: `/Users/kawaiipoer/git/vibe-foundry`
