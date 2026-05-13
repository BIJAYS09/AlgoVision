"""
algorithms/backtracking.py
Backtracking implementations with state generation for grid visualization.
Phase 4 — N-Queens and Sudoku solver.
"""
from typing import List, Dict, Any, Optional
import copy


# ─── N-Queens ──────────────────────────────────────────────────────

def n_queens(n: int) -> List[Dict[str, Any]]:
    """
    Solve N-Queens and generate backtracking states for visualization.
    Returns all states including placements, conflicts, and backtracks.
    """
    states: List[Dict[str, Any]] = []
    board = [[-1] * n for _ in range(n)]   # -1 = empty, 0 = queen, 1 = attacked
    solutions: List[List[List[int]]] = []

    states.append({
        "step": 0, "action": "initial",
        "board": copy.deepcopy(board), "n": n,
        "row": None, "col": None,
        "description": f"N-Queens on a {n}×{n} board. Place {n} queens, none attacking each other."
    })

    def is_safe(row: int, col: int) -> bool:
        for r in range(row):
            c = board[r].index(0) if 0 in board[r] else -1
            if c == -1:
                continue
            if c == col or abs(r - row) == abs(c - col):
                return False
        return True

    def solve(row: int) -> bool:
        if row == n:
            solutions.append(copy.deepcopy(board))
            states.append({
                "step": len(states), "action": "solution",
                "board": copy.deepcopy(board), "n": n,
                "row": None, "col": None,
                "solutions_found": len(solutions),
                "description": f"Solution {len(solutions)} found!"
            })
            return True   # return False to find all solutions

        for col in range(n):
            states.append({
                "step": len(states), "action": "try",
                "board": copy.deepcopy(board), "n": n,
                "row": row, "col": col,
                "description": f"Try queen at row {row}, col {col}"
            })

            if is_safe(row, col):
                board[row] = [-1] * n
                board[row][col] = 0   # queen
                states.append({
                    "step": len(states), "action": "place",
                    "board": copy.deepcopy(board), "n": n,
                    "row": row, "col": col,
                    "description": f"Place queen at ({row}, {col}) — safe!"
                })

                if solve(row + 1):
                    return True

                # Backtrack
                board[row] = [-1] * n
                states.append({
                    "step": len(states), "action": "backtrack",
                    "board": copy.deepcopy(board), "n": n,
                    "row": row, "col": col,
                    "description": f"Backtrack from ({row}, {col}) — no solution found down this path"
                })
            else:
                states.append({
                    "step": len(states), "action": "conflict",
                    "board": copy.deepcopy(board), "n": n,
                    "row": row, "col": col,
                    "description": f"Conflict at ({row}, {col}) — queen attacks another"
                })

        return False

    solve(0)

    states.append({
        "step": len(states), "action": "done",
        "board": copy.deepcopy(board) if solutions else [[-1]*n for _ in range(n)],
        "n": n,
        "solutions_found": len(solutions),
        "description": f"Done. Found {len(solutions)} solution(s) for {n}-Queens."
    })
    return states


# ─── Sudoku Solver ──────────────────────────────────────────────────

def sudoku_solver(grid: List[List[int]]) -> List[Dict[str, Any]]:
    """
    Solve a 9×9 Sudoku with backtracking and record states.
    0 = empty cell.
    """
    states: List[Dict[str, Any]] = []
    board = copy.deepcopy(grid)

    states.append({
        "step": 0, "action": "initial",
        "board": copy.deepcopy(board),
        "row": None, "col": None, "digit": None,
        "description": "Sudoku solver — backtracking through empty cells"
    })

    def is_valid(r: int, c: int, num: int) -> bool:
        if num in board[r]:
            return False
        if num in [board[i][c] for i in range(9)]:
            return False
        br, bc = (r // 3) * 3, (c // 3) * 3
        for i in range(br, br + 3):
            for j in range(bc, bc + 3):
                if board[i][j] == num:
                    return False
        return True

    def find_empty() -> Optional[tuple]:
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    return r, c
        return None

    def solve() -> bool:
        pos = find_empty()
        if not pos:
            return True
        r, c = pos

        for num in range(1, 10):
            states.append({
                "step": len(states), "action": "try",
                "board": copy.deepcopy(board),
                "row": r, "col": c, "digit": num,
                "description": f"Try {num} at ({r},{c})"
            })
            if is_valid(r, c, num):
                board[r][c] = num
                states.append({
                    "step": len(states), "action": "place",
                    "board": copy.deepcopy(board),
                    "row": r, "col": c, "digit": num,
                    "description": f"Place {num} at ({r},{c})"
                })
                if solve():
                    return True
                board[r][c] = 0
                states.append({
                    "step": len(states), "action": "backtrack",
                    "board": copy.deepcopy(board),
                    "row": r, "col": c, "digit": num,
                    "description": f"Backtrack: remove {num} from ({r},{c})"
                })

        return False

    solved = solve()
    states.append({
        "step": len(states), "action": "done",
        "board": copy.deepcopy(board),
        "row": None, "col": None, "digit": None,
        "description": "Sudoku solved!" if solved else "No solution exists."
    })
    return states
