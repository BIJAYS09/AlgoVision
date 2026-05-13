# System Architecture

## Core Principle

```
AI → Generates structured execution states
Frontend → Animates those states
```

AI does NOT directly animate graphics. This separation makes the system:
- Scalable to hundreds of algorithms
- Reusable across frontends
- Easier to debug
- Flexible and testable

---

## Agent Pipeline (LangGraph)

```
User Input
   ↓
Intent Agent          → Understands request, extracts algorithm + input data
   ↓
RAG Retrieval         → Fetches algorithm templates from ChromaDB (fewer hallucinations)
   ↓
Algorithm Agent       → Generates pseudocode, time/space complexity, explanation
   ↓
State Generator       → Most important agent. Generates deterministic execution states
   ↓
Explanation Agent     → Per-step educational explanations
   ↓
Visualization Mapper  → Converts states to frontend animation DSL
   ↓
Frontend
```

---

## Universal Animation DSL

Frontend only understands these actions:

| Action | Description |
|---|---|
| `compare` | Highlight two elements being compared |
| `swap` | Animate two elements swapping positions |
| `merge` | Highlight a merge region |
| `place` | Place an element in its position |
| `move_disk` | Move a disk from one peg to another |
| `visit` | Mark a graph node as visited |
| `enqueue` / `dequeue` | Queue operations for BFS |
| `highlight_edge` | Highlight a graph edge |
| `update_dist` | Update Dijkstra distance label |
| `lock` | Mark element as finalized/sorted |
| `highlight` | General highlight |
| `recurse` | Show recursion call |
| `done` | Algorithm complete |

---

## WebSocket Protocol

```
Client → Server:  { "query": "visualize quicksort", "speed": 2 }
Server → Client:  { "type": "pipeline_start" }
Server → Client:  { "type": "metadata", "algorithm": ..., "pseudocode": ... }
Server → Client:  { "type": "step", "step": 0, "action": "compare", ... }
Server → Client:  { "type": "step", "step": 1, "action": "swap", ... }
...
Client → Server:  { "action": "pause" }
Client → Server:  { "action": "speed", "value": 4 }
Client → Server:  { "action": "seek", "step": 10 }
Server → Client:  { "type": "complete" }
```

---

## Frontend Components

```
/components
  /sorting
    SortingVisualizer.tsx    — Bar chart for Bubble/Merge/Quick Sort
  /graphs
    GraphVisualizer.tsx      — SVG graph for BFS/DFS/Dijkstra
  /trees
    AVLTreeVisualizer.tsx    — (Phase 4)
  /visualizers
    TowerOfHanoiVisualizer.tsx
  /controls
    AnimationControls.tsx    — Play/Pause/Step/Speed
  /panels
    AlgorithmPanel.tsx       — Name, complexity, pseudocode
    ExplanationPanel.tsx     — AI explanations

/hooks
  useAnimationEngine.ts      — Deterministic animation state machine

/services
  websocketService.ts        — WS connection to backend
```

---

## Pydantic Schemas (Backend)

All AI outputs are validated with Pydantic v2:

```python
class SwapAction(BaseModel):
    action: Literal["swap"]
    step: int
    i: int
    j: int
    array: List[int]
    description: str
```

Benefits: predictable outputs, frontend safety, validation.

---

## RAG Strategy

Instead of asking the LLM to invent algorithms every time, ChromaDB stores:
- Algorithm templates
- Pseudocode examples
- Execution examples
- Complexity explanations

This reduces hallucinations and makes outputs consistent.
