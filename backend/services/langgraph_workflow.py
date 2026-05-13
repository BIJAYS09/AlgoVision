"""
LangGraph Workflow
─────────────────
User Input
   ↓
Intent Agent
   ↓
RAG Retrieval
   ↓
Algorithm Agent
   ↓
State Generator
   ↓
Explanation Agent
   ↓
Visualization Mapper
   ↓
Frontend
"""
from typing import TypedDict, Optional, List, Dict, Any
from langgraph.graph import StateGraph, END
from agents.intent_agent import IntentAgent
from agents.algorithm_agent import AlgorithmAgent
from agents.state_generator import StateGeneratorAgent
from agents.visualization_mapper import VisualizationMapperAgent
from rag.retriever import RAGRetriever


class PipelineState(TypedDict):
    user_input: str
    algorithm: Optional[str]
    category: Optional[str]
    input_data: Optional[dict]
    pseudocode: Optional[List[str]]
    time_complexity: Optional[str]
    space_complexity: Optional[str]
    algo_explanation: Optional[str]
    rag_context: Optional[str]
    execution_states: Optional[List[Dict[str, Any]]]
    total_steps: Optional[int]
    animation_instructions: Optional[List[Dict[str, Any]]]
    visualizer_type: Optional[str]
    error: Optional[str]


intent_agent = IntentAgent()
algorithm_agent = AlgorithmAgent()
state_generator = StateGeneratorAgent()
visualization_mapper = VisualizationMapperAgent()
rag_retriever = RAGRetriever()


async def run_intent_agent(state: PipelineState) -> PipelineState:
    try:
        result = await intent_agent.run(state["user_input"])
        return {**state, "algorithm": result.algorithm, "category": result.category,
                "input_data": result.input_data}
    except Exception as e:
        return {**state, "error": f"Intent agent failed: {e}"}


async def run_rag_retrieval(state: PipelineState) -> PipelineState:
    if state.get("error"):
        return state
    try:
        context = await rag_retriever.retrieve(state["algorithm"])
        return {**state, "rag_context": context}
    except Exception:
        return {**state, "rag_context": ""}


async def run_algorithm_agent(state: PipelineState) -> PipelineState:
    if state.get("error"):
        return state
    try:
        result = await algorithm_agent.run(state["algorithm"])
        return {**state, "pseudocode": result.pseudocode,
                "time_complexity": result.time_complexity,
                "space_complexity": result.space_complexity,
                "algo_explanation": result.explanation}
    except Exception as e:
        return {**state, "error": f"Algorithm agent failed: {e}"}


def run_state_generator(state: PipelineState) -> PipelineState:
    if state.get("error"):
        return state
    try:
        result = state_generator.run(state["algorithm"], state.get("input_data"))
        return {**state, "execution_states": result.states, "total_steps": result.total_steps}
    except Exception as e:
        return {**state, "error": f"State generator failed: {e}"}


def run_visualization_mapper(state: PipelineState) -> PipelineState:
    if state.get("error"):
        return state
    try:
        result = visualization_mapper.run(state["algorithm"], state["execution_states"])
        return {**state, "animation_instructions": result.animation_instructions,
                "visualizer_type": result.visualizer_type}
    except Exception as e:
        return {**state, "error": f"Visualization mapper failed: {e}"}


def build_workflow() -> StateGraph:
    workflow = StateGraph(PipelineState)

    workflow.add_node("intent_agent", run_intent_agent)
    workflow.add_node("rag_retrieval", run_rag_retrieval)
    workflow.add_node("algorithm_agent", run_algorithm_agent)
    workflow.add_node("state_generator", run_state_generator)
    workflow.add_node("visualization_mapper", run_visualization_mapper)

    workflow.set_entry_point("intent_agent")
    workflow.add_edge("intent_agent", "rag_retrieval")
    workflow.add_edge("rag_retrieval", "algorithm_agent")
    workflow.add_edge("algorithm_agent", "state_generator")
    workflow.add_edge("state_generator", "visualization_mapper")
    workflow.add_edge("visualization_mapper", END)

    return workflow.compile()


# Singleton compiled graph
graph = build_workflow()


async def run_pipeline(user_input: str) -> PipelineState:
    initial_state: PipelineState = {
        "user_input": user_input,
        "algorithm": None, "category": None, "input_data": None,
        "pseudocode": None, "time_complexity": None, "space_complexity": None,
        "algo_explanation": None, "rag_context": None, "execution_states": None,
        "total_steps": None, "animation_instructions": None, "visualizer_type": None,
        "error": None,
    }
    return await graph.ainvoke(initial_state)
