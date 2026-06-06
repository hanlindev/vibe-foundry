# Product Requirements Document (PRD)
## Python + React Full-Stack AI Prototype Template

### Overview
A **Shadcn-style repository** for framework-specific opinionated modules that can be copied to projects, used or customized directly in the projects they are copied to.

Reusable template for rapidly building full-stack AI prototypes with Python (FastAPI) backend and React/Next.js frontend. Designed for AI-assisted development and quick prototyping.

---

## 1. Objectives
- **Speed**: Rapid prototype deployment
- **Clarity**: Clean, well-documented codebase
- **Flexibility**: Adaptable to various AI use cases
- **Maintainability**: Follows best practices for production readiness

## 2. Tech Stack

| Layer | Technology | Justification |
|-------|------------|---------------|
| Backend | FastAPI (Python 3.12+) | Async, auto-docs, LLM-friendly |
| Frontend | React 18+/Next.js 14+ (TypeScript) | Modern, component-based |
| Styling | Tailwind CSS | Rapid UI development |
| LLM | Mistral API & OpenAI-compatible | Flexible AI integration |
| Package Manager | uv (backend), pnpm (frontend) | Fast, reliable |

## 3. Module Repository Structure

```
vibe-foundry/
├── fastapi/              # FastAPI modules
│   └── modules/
│       ├── auth-jwt/
│       │   ├── __init__.py
│       │   └── README.md
│       ├── api-cors/
│       │   ├── __init__.py
│       │   └── README.md
│       └── ...
├── nextjs/               # Next.js modules  
│   └── modules/
│       ├── chat-ui/
│       │   ├── index.ts
│       │   └── README.md
│       └── ...
└── doc/
    ├── PRD.md
    ├── MODULES.md
    ├── MODULE_FORMAT.md
    ├── AGENT_PROMPT.md
    └── SUMMARY.md
```

## 4. Module Characteristics

Each module in this repository:

- [ ] Self-contained with clear dependencies
- [ ] Follows framework conventions (FastAPI/Next.js)
- [ ] Includes comprehensive README.md documentation
- [ ] Uses standard structure (see MODULE_FORMAT.md)
- [ ] Can be copied and used directly in projects
- [ ] Can be customized after copying
- [ ] Has explicit dependency declarations



## 7. Success Criteria
- [ ] Modules are self-contained and copy-paste ready
- [ ] Each module has comprehensive README.md
- [ ] All dependencies are clearly documented
- [ ] Modules follow the standard format
- [ ] Modules can be customized after copying

## 8. Next Steps
1. Create example FastAPI modules in `/fastapi/modules/`
2. Create example Next.js modules in `/nextjs/modules/`
3. Build comprehensive module catalog
4. Add more documentation for each module

---
*Last updated: 2026-06-06*
