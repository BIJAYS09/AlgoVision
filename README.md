# AI-Powered Algorithm Visualization Platform

An intelligent multi-agent system that dynamically visualizes algorithms using AI agents.

## Algorithms Supported
- Bubble Sort, Merge Sort, Quick Sort
- Tower of Hanoi
- BFS, DFS, Dijkstra
- AVL Trees, Dynamic Programming, Backtracking (Phase 4)

## Core Architecture

```
AI → Generates structured execution states
Frontend → Animates those states
```

## Tech Stack
| Layer | Tech |
|---|---|
| Frontend | React, TypeScript, Framer Motion, D3.js, Tailwind CSS |
| Backend | Python, FastAPI, WebSockets |
| AI | LangChain, LangGraph, OpenAI Structured Outputs |
| Database | PostgreSQL, ChromaDB |
| Deploy | Docker, Vercel, Railway |

## Getting Started

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Docker
```bash
docker-compose up --build
```

## MVP Phases
| Phase | Focus |
|---|---|
| 1 | Basic platform + Bubble Sort + Tower of Hanoi |
| 2 | AI Integration (LangGraph agents) |
| 3 | DFS, BFS, Dijkstra, Merge Sort, Quick Sort, AVL Trees |
| 4 | Recursion trees, DP tables, pathfinding grids |
| 5 | AI Tutor: quizzes, explanations, interactive tutoring |
