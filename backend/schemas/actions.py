from pydantic import BaseModel
from typing import Literal, Optional, List, Union


# ── Sorting Actions ────────────────────────────────────────────────

class CompareAction(BaseModel):
    action: Literal["compare"]
    step: int
    indices: List[int]
    array: List[int]
    description: str


class SwapAction(BaseModel):
    action: Literal["swap"]
    step: int
    i: int
    j: int
    array: List[int]
    description: str


class MergeAction(BaseModel):
    action: Literal["merge"]
    step: int
    left: int
    right: int
    mid: int
    array: List[int]
    description: str


class PartitionAction(BaseModel):
    action: Literal["partition"]
    step: int
    pivot_index: int
    array: List[int]
    description: str


class SortedElementAction(BaseModel):
    action: Literal["sorted-element"]
    step: int
    index: int
    array: List[int]
    description: str


# ── Tower of Hanoi Actions ─────────────────────────────────────────

class MoveDiskAction(BaseModel):
    action: Literal["move_disk"]
    step: int
    disk: int
    from_peg: str
    to_peg: str
    description: str


# ── Graph Actions ──────────────────────────────────────────────────

class VisitNodeAction(BaseModel):
    action: Literal["visit"]
    step: int
    node: str
    via: Optional[str] = None
    description: str


class EnqueueAction(BaseModel):
    action: Literal["enqueue"]
    step: int
    node: str
    queue: List[str]
    description: str


class UpdateDistAction(BaseModel):
    action: Literal["update_dist"]
    step: int
    node: str
    new_dist: float
    via: str
    description: str


class HighlightEdgeAction(BaseModel):
    action: Literal["highlight_edge"]
    step: int
    from_node: str
    to_node: str
    description: str


# ── Union type for all actions ─────────────────────────────────────

AnimationAction = Union[
    CompareAction,
    SwapAction,
    MergeAction,
    PartitionAction,
    SortedElementAction,
    MoveDiskAction,
    VisitNodeAction,
    EnqueueAction,
    UpdateDistAction,
    HighlightEdgeAction,
]


# ── Agent output schemas ───────────────────────────────────────────

class IntentOutput(BaseModel):
    algorithm: str
    category: Literal["sorting", "recursion", "graph", "tree", "dynamic-programming", "backtracking"]
    input_data: Optional[dict] = None


class AlgorithmOutput(BaseModel):
    algorithm: str
    pseudocode: List[str]
    time_complexity: str
    space_complexity: str
    explanation: str


class ExecutionStates(BaseModel):
    algorithm: str
    total_steps: int
    states: List[dict]


class ExplanationOutput(BaseModel):
    step: int
    action: str
    explanation: str
    key_insight: Optional[str] = None


class VisualizationMapOutput(BaseModel):
    algorithm: str
    visualizer_type: Literal["bars", "graph", "tree", "towers", "grid", "table"]
    animation_instructions: List[dict]
