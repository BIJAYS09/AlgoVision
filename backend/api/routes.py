from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from services.langgraph_workflow import run_pipeline
from agents.state_generator import StateGeneratorAgent
from agents.explanation_agent import ExplanationAgent

router = APIRouter()
state_generator = StateGeneratorAgent()
explanation_agent = ExplanationAgent()


class VisualizeRequest(BaseModel):
    query: str
    input_data: Optional[dict] = None


class ExplainRequest(BaseModel):
    algorithm: str
    step: int
    action: str
    description: str
    state_context: str


@router.post("/visualize")
async def visualize(req: VisualizeRequest):
    """Run full pipeline: Intent → RAG → Algorithm → States → Visualization"""
    result = await run_pipeline(req.query)
    if result.get("error"):
        raise HTTPException(status_code=500, detail=result["error"])
    return result


@router.post("/states")
async def get_states(req: VisualizeRequest):
    """Directly generate execution states for a known algorithm"""
    result = state_generator.run(req.query, req.input_data)
    return result


@router.post("/explain")
async def explain_step(req: ExplainRequest):
    """Get AI explanation for a specific algorithm step"""
    result = await explanation_agent.run(
        algorithm=req.algorithm,
        step=req.step,
        action=req.action,
        description=req.description,
        state_context=req.state_context,
    )
    return result


@router.get("/algorithms")
async def list_algorithms():
    """List all supported algorithms"""
    return {
        "algorithms": [
            {"id": "bubble-sort", "name": "Bubble Sort", "category": "sorting"},
            {"id": "merge-sort", "name": "Merge Sort", "category": "sorting"},
            {"id": "quick-sort", "name": "Quick Sort", "category": "sorting"},
            {"id": "tower-of-hanoi", "name": "Tower of Hanoi", "category": "recursion"},
            {"id": "bfs", "name": "BFS", "category": "graph"},
            {"id": "dfs", "name": "DFS", "category": "graph"},
            {"id": "dijkstra", "name": "Dijkstra", "category": "graph"},
        ]
    }
