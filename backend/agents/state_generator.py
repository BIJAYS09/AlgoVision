"""
agents/state_generator.py  (full version)
The most important agent — generates deterministic execution states.
Uses pure Python implementations, not LLM, for reliability.
"""
from typing import Optional, List, Dict, Any
from schemas.actions import ExecutionStates
from algorithms.implementations import (
    bubble_sort, merge_sort, quick_sort,
    tower_of_hanoi, bfs, dfs, dijkstra
)
from algorithms.avl_tree import avl_insert
from algorithms.dynamic_programming import fibonacci_dp, lcs_dp, knapsack_dp
from algorithms.backtracking import n_queens, sudoku_solver


DEFAULT_GRAPH_ADJ: Dict[str, List[str]] = {
    "A": ["B", "D"],
    "B": ["A", "C", "E"],
    "C": ["B", "F"],
    "D": ["A", "E", "G"],
    "E": ["B", "D", "F", "H"],
    "F": ["C", "E", "H"],
    "G": ["D", "H"],
    "H": ["E", "F", "G"],
}

DEFAULT_GRAPH_WEIGHTED: Dict[str, List[Dict]] = {
    "A": [{"node": "B", "weight": 4}, {"node": "D", "weight": 2}],
    "B": [{"node": "A", "weight": 4}, {"node": "C", "weight": 3}, {"node": "E", "weight": 5}],
    "C": [{"node": "B", "weight": 3}, {"node": "F", "weight": 2}],
    "D": [{"node": "A", "weight": 2}, {"node": "E", "weight": 3}, {"node": "G", "weight": 6}],
    "E": [{"node": "B", "weight": 5}, {"node": "D", "weight": 3}, {"node": "F", "weight": 1}, {"node": "H", "weight": 4}],
    "F": [{"node": "C", "weight": 2}, {"node": "E", "weight": 1}, {"node": "H", "weight": 3}],
    "G": [{"node": "D", "weight": 6}, {"node": "H", "weight": 2}],
    "H": [{"node": "E", "weight": 4}, {"node": "F", "weight": 3}, {"node": "G", "weight": 2}],
}


class StateGeneratorAgent:
    """
    Generates deterministic execution states for every supported algorithm.
    This is the most critical agent — its output drives the entire animation.
    """

    def run(
        self,
        algorithm: str,
        input_data: Optional[Dict[str, Any]] = None
    ) -> ExecutionStates:

        inp = input_data or {}
        states: List[Dict[str, Any]] = []

        # ── Sorting ──────────────────────────────────────────────────
        if algorithm == "bubble-sort":
            arr = inp.get("array", [8, 3, 5, 1, 9, 2, 7, 4])
            states = bubble_sort(arr)

        elif algorithm == "merge-sort":
            arr = inp.get("array", [6, 3, 8, 1, 5, 9, 2, 7])
            states = merge_sort(arr)

        elif algorithm == "quick-sort":
            arr = inp.get("array", [7, 2, 9, 1, 5, 8, 3, 6])
            states = quick_sort(arr)

        # ── Recursion ─────────────────────────────────────────────────
        elif algorithm == "tower-of-hanoi":
            n = min(int(inp.get("disks", 3)), 7)
            states = tower_of_hanoi(n)

        # ── Graph ──────────────────────────────────────────────────────
        elif algorithm == "bfs":
            start = inp.get("start", "A")
            graph = inp.get("graph", DEFAULT_GRAPH_ADJ)
            states = bfs(graph, start)

        elif algorithm == "dfs":
            start = inp.get("start", "A")
            graph = inp.get("graph", DEFAULT_GRAPH_ADJ)
            states = dfs(graph, start)

        elif algorithm == "dijkstra":
            start = inp.get("start", "A")
            graph = inp.get("graph", DEFAULT_GRAPH_WEIGHTED)
            states = dijkstra(graph, start)

        # ── Tree ──────────────────────────────────────────────────────
        elif algorithm == "avl-tree":
            values = inp.get("values", [10, 20, 30, 15, 25, 5, 35])
            states = avl_insert(values)

        # ── Dynamic Programming ───────────────────────────────────────
        elif algorithm == "fibonacci":
            n = min(int(inp.get("n", 10)), 20)
            states = fibonacci_dp(n)

        elif algorithm == "lcs":
            s1 = inp.get("s1", "ABCBDAB")
            s2 = inp.get("s2", "BDCABA")
            states = lcs_dp(s1[:12], s2[:12])

        elif algorithm == "knapsack":
            weights  = inp.get("weights",  [2, 3, 4, 5])
            values   = inp.get("values",   [3, 4, 5, 6])
            capacity = int(inp.get("capacity", 8))
            states = knapsack_dp(weights, values, capacity)

        # ── Backtracking ──────────────────────────────────────────────
        elif algorithm == "n-queens":
            n = min(int(inp.get("n", 6)), 8)
            states = n_queens(n)

        elif algorithm == "sudoku":
            grid = inp.get("grid", [
                [5,3,0,0,7,0,0,0,0],
                [6,0,0,1,9,5,0,0,0],
                [0,9,8,0,0,0,0,6,0],
                [8,0,0,0,6,0,0,0,3],
                [4,0,0,8,0,3,0,0,1],
                [7,0,0,0,2,0,0,0,6],
                [0,6,0,0,0,0,2,8,0],
                [0,0,0,4,1,9,0,0,5],
                [0,0,0,0,8,0,0,7,9],
            ])
            states = sudoku_solver(grid)

        else:
            states = [{
                "step": 0, "action": "error",
                "description": f"Algorithm '{algorithm}' not yet implemented."
            }]

        return ExecutionStates(
            algorithm=algorithm,
            total_steps=len(states),
            states=states,
        )
