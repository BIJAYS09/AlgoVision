"""
algorithms/dynamic_programming.py
Dynamic Programming implementations with state generation.
Phase 4 — LCS, Knapsack, Fibonacci with DP table visualization.
"""
from typing import List, Dict, Any


# ─── Fibonacci with memoization ───────────────────────────────────

def fibonacci_dp(n: int) -> List[Dict[str, Any]]:
    """Generate DP table states for Fibonacci(n)."""
    states: List[Dict[str, Any]] = []
    dp = [0] * (n + 1)

    states.append({
        "step": 0, "action": "initial",
        "dp": dp[:], "current_index": None,
        "description": f"Build Fibonacci DP table for n={n}. dp[0]=0, dp[1]=1"
    })

    if n == 0:
        states.append({"step": 1, "action": "done", "dp": [0], "description": "F(0) = 0"})
        return states

    dp[0] = 0
    dp[1] = 1

    states.append({
        "step": len(states), "action": "base-case",
        "dp": dp[:], "current_index": 0,
        "description": "Base case: dp[0]=0, dp[1]=1"
    })

    for i in range(2, n + 1):
        states.append({
            "step": len(states), "action": "compute",
            "dp": dp[:], "current_index": i,
            "using": [i - 1, i - 2],
            "description": f"dp[{i}] = dp[{i-1}] + dp[{i-2}] = {dp[i-1]} + {dp[i-2]}"
        })
        dp[i] = dp[i - 1] + dp[i - 2]
        states.append({
            "step": len(states), "action": "filled",
            "dp": dp[:], "current_index": i,
            "description": f"dp[{i}] = {dp[i]}"
        })

    states.append({
        "step": len(states), "action": "done",
        "dp": dp[:], "current_index": None,
        "description": f"Fibonacci({n}) = {dp[n]}"
    })
    return states


# ─── Longest Common Subsequence ───────────────────────────────────

def lcs_dp(s1: str, s2: str) -> List[Dict[str, Any]]:
    """Generate 2D DP table states for LCS(s1, s2)."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    states: List[Dict[str, Any]] = []

    states.append({
        "step": 0, "action": "initial",
        "dp": [row[:] for row in dp],
        "s1": s1, "s2": s2,
        "current": None,
        "description": f"LCS of '{s1}' and '{s2}'. Build {m+1}×{n+1} DP table."
    })

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            states.append({
                "step": len(states), "action": "compare",
                "dp": [row[:] for row in dp],
                "current": [i, j],
                "chars": [s1[i - 1], s2[j - 1]],
                "description": f"Compare s1[{i-1}]='{s1[i-1]}' and s2[{j-1}]='{s2[j-1]}'"
            })
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                states.append({
                    "step": len(states), "action": "match",
                    "dp": [row[:] for row in dp],
                    "current": [i, j],
                    "description": f"Match! dp[{i}][{j}] = dp[{i-1}][{j-1}]+1 = {dp[i][j]}"
                })
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                states.append({
                    "step": len(states), "action": "no-match",
                    "dp": [row[:] for row in dp],
                    "current": [i, j],
                    "description": f"No match. dp[{i}][{j}] = max({dp[i-1][j]},{dp[i][j-1]}) = {dp[i][j]}"
                })

    states.append({
        "step": len(states), "action": "done",
        "dp": [row[:] for row in dp],
        "current": None,
        "description": f"LCS length = {dp[m][n]}"
    })
    return states


# ─── 0/1 Knapsack ─────────────────────────────────────────────────

def knapsack_dp(
    weights: List[int],
    values:  List[int],
    capacity: int
) -> List[Dict[str, Any]]:
    """Generate DP table states for 0/1 Knapsack."""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    states: List[Dict[str, Any]] = []

    states.append({
        "step": 0, "action": "initial",
        "dp": [row[:] for row in dp],
        "weights": weights, "values": values, "capacity": capacity,
        "description": f"Knapsack: {n} items, capacity={capacity}"
    })

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            states.append({
                "step": len(states), "action": "consider",
                "dp": [row[:] for row in dp],
                "current": [i, w], "item": i - 1,
                "item_weight": weights[i - 1], "item_value": values[i - 1],
                "description": f"Item {i} (w={weights[i-1]}, v={values[i-1]}) with capacity {w}"
            })
            if weights[i - 1] <= w:
                with_item    = dp[i - 1][w - weights[i - 1]] + values[i - 1]
                without_item = dp[i - 1][w]
                dp[i][w] = max(with_item, without_item)
                states.append({
                    "step": len(states), "action": "take-max",
                    "dp": [row[:] for row in dp],
                    "current": [i, w],
                    "description": f"dp[{i}][{w}] = max({without_item}, {with_item}) = {dp[i][w]}"
                })
            else:
                dp[i][w] = dp[i - 1][w]
                states.append({
                    "step": len(states), "action": "skip",
                    "dp": [row[:] for row in dp],
                    "current": [i, w],
                    "description": f"Item too heavy. dp[{i}][{w}] = dp[{i-1}][{w}] = {dp[i][w]}"
                })

    states.append({
        "step": len(states), "action": "done",
        "dp": [row[:] for row in dp],
        "current": None,
        "description": f"Max value = {dp[n][capacity]}"
    })
    return states
