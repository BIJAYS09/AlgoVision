from schemas.actions import VisualizationMapOutput
from typing import List, Dict, Any


VISUALIZER_MAP = {
    "bubble-sort": "bars",
    "merge-sort": "bars",
    "quick-sort": "bars",
    "tower-of-hanoi": "towers",
    "bfs": "graph",
    "dfs": "graph",
    "dijkstra": "graph",
    "avl-tree": "tree",
    "dynamic-programming": "table",
    "backtracking": "grid",
}


class VisualizationMapperAgent:
    """
    Converts raw execution states into frontend animation instructions.
    Maps each action type to the correct animation DSL primitive.
    """

    ACTION_TO_ANIMATION = {
        # Sorting
        "compare": {"animation": "highlight", "color": "warning"},
        "swap": {"animation": "swap", "color": "danger"},
        "merge-start": {"animation": "highlight-range", "color": "info"},
        "place": {"animation": "place", "color": "success"},
        "merged": {"animation": "highlight-range", "color": "success"},
        "pivot": {"animation": "highlight", "color": "danger"},
        "partition": {"animation": "place", "color": "success"},
        "sorted-element": {"animation": "lock", "color": "success"},
        # Hanoi
        "move_disk": {"animation": "move", "color": "info"},
        # Graph
        "visit": {"animation": "visit", "color": "success"},
        "dequeue": {"animation": "highlight", "color": "warning"},
        "enqueue": {"animation": "enqueue", "color": "info"},
        "relax": {"animation": "highlight-edge", "color": "warning"},
        "update_dist": {"animation": "update-label", "color": "success"},
        "finalize": {"animation": "lock", "color": "success"},
        # Generic
        "initial": {"animation": "init", "color": "default"},
        "done": {"animation": "complete", "color": "success"},
    }

    def run(self, algorithm: str, states: List[Dict[str, Any]]) -> VisualizationMapOutput:
        visualizer_type = VISUALIZER_MAP.get(algorithm, "bars")
        animation_instructions = []

        for state in states:
            action = state.get("action", "")
            anim_meta = self.ACTION_TO_ANIMATION.get(action, {"animation": "highlight", "color": "default"})

            instruction = {
                "step": state.get("step", 0),
                "action": action,
                "animation": anim_meta["animation"],
                "color": anim_meta["color"],
                "description": state.get("description", ""),
                "data": {k: v for k, v in state.items() if k not in ("step", "action", "description")},
            }
            animation_instructions.append(instruction)

        return VisualizationMapOutput(
            algorithm=algorithm,
            visualizer_type=visualizer_type,
            animation_instructions=animation_instructions,
        )
