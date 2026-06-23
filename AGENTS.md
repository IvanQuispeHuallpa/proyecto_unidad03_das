# AGENTS.md — DAS_U3_PROYECTO (SISTA)

## Project Overview

University tutoring management system ("Sistema de Tutoría UPT") for tracking student academic performance. Web app with Python HTTP server backend + SQLite database.

## How to Run

### Web app (recommended)
```bash
cd src\web
python server.py
# Opens at http://localhost:8000
```

Or double-click `src\web\iniciar_web.bat`.

### Desktop app (legacy)
```bash
python src/sistema.py
```

## Architecture

- **Backend:** `src/web/server.py` — Python `http.server` API + static file server
- **Frontend:** `src/web/index.html` — Vanilla HTML/CSS/JS single-page app
- **Database:** `src/sistema.db` (auto-created on first run)
- **Entry point:** `server.py` — calls `init_db()` on startup

### Web App Structure

```
src/web/
├── server.py          # HTTP server (stdlib only)
├── index.html         # SPA frontend
└── iniciar_web.bat    # Launch script
```

## Frontend Features

- 3-mode toggle: Ver por Curso, Ver por Docente, Ver por Alumno
- Live search filtering in left sidebar
- Cross-navigation between all 3 modes (click on linked names)
- Grade breakdown per unit with color-coded risk indicators
- Unidad selector (1/2/3) in header
- No external dependencies — vanilla JS only

## API Endpoints

| Endpoint | Params | Returns |
|----------|--------|---------|
| `GET /api/cursos` | — | All courses |
| `GET /api/curso/:id` | `?unidad=N` | Course detail + students |
| `GET /api/docentes` | — | All teachers |
| `GET /api/docente/:name` | `?unidad=N` | Teacher detail + courses/students |
| `GET /api/alumnos` | `?unidad=N` | All students with min grade |
| `GET /api/alumno/:id` | `?unidad=N` | Student detail + courses + grade breakdown |

## Database Schema

6 tables: `usuarios`, `estudiantes`, `cursos`, `secciones`, `notas`, `unidades`

Key relationships:
- `estudiantes (1) → (N) notas → (N) unidades`
- `cursos (1) → (N) secciones → (N) notas`

Grade formula: `promedio = actitudinal×0.10 + procedimental×0.30 + examen×0.50`

Auto-migration on startup adds missing columns. Seed data: 100 students, 60 courses, 11 professors, 77 sections.

## Key Commands

```bash
# Run the web app
python src/web/server.py

# Run desktop app (legacy)
python src/sistema.py

# Delete database to reset (re-seeds on next run)
del src\sistema.db

# Render PlantUML diagrams
java -jar plantuml.jar diagramas\C4_Contexto.puml
```

## Project Structure

```
DAS_U3_PROYECTO/
├── src/
│   ├── web/                 # Web app
│   │   ├── server.py        # HTTP server API
│   │   ├── index.html       # SPA frontend
│   │   └── iniciar_web.bat  # Launch script
│   ├── sistema.py           # Desktop app (legacy)
│   ├── sistema.db           # SQLite database (auto-generated)
│   └── iniciar.bat          # Desktop launch script
├── docs/
│   ├── especificaciones/
│   ├── modulos/
│   └── arquitectura/
├── entregables/
│   ├── tablas-das/
│   ├── casos-de-uso/
│   └── dot-voting/
├── scripts/
├── diagramas/
└── referencias/
```

## Development Notes

- Zero external dependencies — Python stdlib only
- No build system, no package manager, no CI/CD
- Risk thresholds: <7 crítico, <12 regular, ≥11 aprobado (same as desktop)
- `docs/especificaciones/REQUIREMENTS.md` is the authoritative system specification
