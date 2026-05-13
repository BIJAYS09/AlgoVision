# Setup & Run Guide

## Prerequisites
- Python 3.11+
- Node.js 20+
- Docker (optional, for full stack)
- OpenAI API key

---

## Option 1 — Run without Docker (Recommended for development)

### 1. Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate      # Linux/Mac
# venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Set your OpenAI API key
cp .env.example .env
# Edit .env and add:  OPENAI_API_KEY=sk-your-key-here

# Start the server
python run.py
# OR:
# uvicorn main:app --reload --port 8000
```

Backend runs at:
- API:      http://localhost:8000
- Docs:     http://localhost:8000/docs
- WebSocket: ws://localhost:8000/ws/visualize

### 2. Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs at: http://localhost:3000

---

## Option 2 — Docker (Full stack)

```bash
# From the project root
cp .env.example .env
# Edit .env with your OPENAI_API_KEY

docker-compose up --build
```

Services:
- Frontend:  http://localhost:3000
- Backend:   http://localhost:8000
- ChromaDB:  http://localhost:8001
- Postgres:  localhost:5432

---

## Run Tests

```bash
cd backend
pytest tests/ -v
```

---

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | /api/visualize | Full pipeline — intent → states |
| POST | /api/states | Direct state generation |
| POST | /api/explain | AI step explanation |
| GET  | /api/algorithms | List all algorithms |
| WS   | /ws/visualize | Real-time step streaming |

### Example: Generate states

```bash
curl -X POST http://localhost:8000/api/states \
  -H "Content-Type: application/json" \
  -d '{"query": "bubble-sort", "input_data": {"array": [5,3,8,1,9,2]}}'
```

### Example: Full pipeline

```bash
curl -X POST http://localhost:8000/api/visualize \
  -H "Content-Type: application/json" \
  -d '{"query": "Visualize quicksort with array [7,2,9,1,5,8,3,6]"}'
```

---

## Project Structure

```
project/
├── backend/
│   ├── agents/
│   │   ├── intent_agent.py          # Agent 1 — parse user request
│   │   ├── algorithm_agent.py       # Agent 2 — pseudocode + complexity
│   │   ├── state_generator.py       # Agent 3 — execution states (most important)
│   │   ├── explanation_agent.py     # Agent 4 — step explanations
│   │   └── visualization_mapper.py  # Agent 5 — DSL animation instructions
│   ├── algorithms/
│   │   ├── implementations.py       # Pure Python: sort, graph, hanoi
│   │   ├── avl_tree.py              # AVL tree with rotations
│   │   ├── dynamic_programming.py   # Fibonacci, LCS, Knapsack
│   │   └── backtracking.py          # N-Queens, Sudoku
│   ├── api/
│   │   └── routes.py                # FastAPI REST routes
│   ├── websocket/
│   │   └── handler.py               # Real-time WebSocket streaming
│   ├── services/
│   │   ├── langgraph_workflow.py    # LangGraph multi-agent pipeline
│   │   └── database.py              # PostgreSQL models
│   ├── schemas/
│   │   └── actions.py               # Pydantic schemas for all actions
│   ├── rag/
│   │   └── retriever.py             # ChromaDB RAG retrieval
│   ├── prompts/
│   │   └── templates.py             # All LLM prompts
│   ├── tests/
│   │   └── test_algorithms.py       # pytest test suite
│   ├── main.py                      # FastAPI app entry point
│   ├── config.py                    # Environment config
│   ├── run.py                       # Quick start script
│   └── requirements.txt
│
├── frontend/
│   └── src/
│       ├── pages/
│       │   └── index.tsx            # Main page
│       ├── components/
│       │   ├── sorting/
│       │   │   └── SortingVisualizer.tsx
│       │   ├── graphs/
│       │   │   └── GraphVisualizer.tsx
│       │   ├── trees/
│       │   │   └── AVLTreeVisualizer.tsx
│       │   ├── visualizers/
│       │   │   ├── TowerOfHanoiVisualizer.tsx
│       │   │   ├── DPTableVisualizer.tsx
│       │   │   └── BacktrackingGridVisualizer.tsx
│       │   ├── controls/
│       │   │   └── AnimationControls.tsx
│       │   └── panels/
│       │       ├── AlgorithmPanel.tsx
│       │       ├── ExplanationPanel.tsx
│       │       └── AgentPipelinePanel.tsx
│       ├── hooks/
│       │   ├── useAnimationEngine.ts
│       │   └── useAgentPipeline.ts
│       ├── services/
│       │   ├── apiService.ts
│       │   └── websocketService.ts
│       ├── animations/
│       │   ├── animationDSL.ts
│       │   └── variants.ts
│       └── styles/
│           └── globals.css
│
├── docker/
│   ├── Dockerfile.backend
│   └── Dockerfile.frontend
├── docker-compose.yml
└── README.md
```

---

## Supported Algorithms

| Algorithm | Category | Status |
|-----------|----------|--------|
| Bubble Sort | Sorting | ✅ Phase 1 |
| Merge Sort | Sorting | ✅ Phase 3 |
| Quick Sort | Sorting | ✅ Phase 3 |
| Tower of Hanoi | Recursion | ✅ Phase 1 |
| BFS | Graph | ✅ Phase 3 |
| DFS | Graph | ✅ Phase 3 |
| Dijkstra | Graph | ✅ Phase 3 |
| AVL Tree | Tree | ✅ Phase 3 |
| N-Queens | Backtracking | ✅ Phase 4 |
| Sudoku | Backtracking | ✅ Phase 4 |
| LCS | Dynamic Programming | ✅ Phase 4 |
| Fibonacci DP | Dynamic Programming | ✅ Phase 4 |
| Knapsack | Dynamic Programming | ✅ Phase 4 |
