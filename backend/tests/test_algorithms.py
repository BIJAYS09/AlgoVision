"""
tests/test_algorithms.py
Run with: pytest tests/ -v
"""
import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from algorithms.implementations import (
    bubble_sort, merge_sort, quick_sort,
    tower_of_hanoi, bfs, dfs, dijkstra
)
from algorithms.avl_tree import avl_insert
from algorithms.dynamic_programming import fibonacci_dp, lcs_dp, knapsack_dp
from algorithms.backtracking import n_queens
from agents.state_generator import StateGeneratorAgent, DEFAULT_GRAPH_ADJ, DEFAULT_GRAPH_WEIGHTED


# ── Bubble Sort ────────────────────────────────────────────────────

def test_bubble_sort_basic():
    states = bubble_sort([3, 1, 2])
    assert states[0]['action'] == 'initial'
    assert states[-1]['action'] == 'done'
    assert states[-1]['array'] == [1, 2, 3]

def test_bubble_sort_already_sorted():
    states = bubble_sort([1, 2, 3, 4])
    assert states[-1]['array'] == [1, 2, 3, 4]

def test_bubble_sort_single():
    states = bubble_sort([42])
    assert len(states) >= 1

def test_bubble_sort_has_compare_and_swap():
    states = bubble_sort([3, 1])
    actions = [s['action'] for s in states]
    assert 'compare' in actions
    assert 'swap' in actions


# ── Merge Sort ─────────────────────────────────────────────────────

def test_merge_sort_basic():
    states = merge_sort([5, 2, 4, 1, 3])
    assert states[-1]['action'] == 'done'
    assert states[-1]['array'] == [1, 2, 3, 4, 5]

def test_merge_sort_has_merge_start():
    states = merge_sort([4, 2, 3, 1])
    actions = [s['action'] for s in states]
    assert 'merge-start' in actions
    assert 'merged' in actions


# ── Quick Sort ─────────────────────────────────────────────────────

def test_quick_sort_basic():
    states = quick_sort([7, 2, 9, 1, 5, 8, 3, 6])
    assert states[-1]['action'] == 'done'
    assert states[-1]['array'] == sorted([7, 2, 9, 1, 5, 8, 3, 6])

def test_quick_sort_has_pivot_and_partition():
    states = quick_sort([3, 1, 2])
    actions = [s['action'] for s in states]
    assert 'pivot' in actions
    assert 'partition' in actions


# ── Tower of Hanoi ─────────────────────────────────────────────────

def test_tower_of_hanoi_3_disks():
    states = tower_of_hanoi(3)
    assert states[-1]['action'] == 'done'
    assert states[-1]['pegs']['C'] == [3, 2, 1]
    assert states[-1]['pegs']['A'] == []
    # 2^3 - 1 = 7 moves
    moves = [s for s in states if s['action'] == 'move_disk']
    assert len(moves) == 7

def test_tower_of_hanoi_2_disks():
    states = tower_of_hanoi(2)
    moves = [s for s in states if s['action'] == 'move_disk']
    assert len(moves) == 3  # 2^2 - 1


# ── BFS ────────────────────────────────────────────────────────────

def test_bfs_visits_all_connected():
    states = bfs(DEFAULT_GRAPH_ADJ, 'A')
    final = states[-1]
    assert final['action'] == 'done'
    assert set(final['visited']) == set(DEFAULT_GRAPH_ADJ.keys())

def test_bfs_order_is_breadth_first():
    simple = {'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A'], 'D': ['B']}
    states = bfs(simple, 'A')
    final_visited = states[-1]['visited']
    # A must come before B and C; B and C before D
    assert final_visited.index('A') < final_visited.index('B')
    assert final_visited.index('B') < final_visited.index('D')


# ── DFS ────────────────────────────────────────────────────────────

def test_dfs_visits_all_connected():
    states = dfs(DEFAULT_GRAPH_ADJ, 'A')
    final = states[-1]
    assert final['action'] == 'done'
    assert set(final['visited']) == set(DEFAULT_GRAPH_ADJ.keys())


# ── Dijkstra ───────────────────────────────────────────────────────

def test_dijkstra_correct_distances():
    states = dijkstra(DEFAULT_GRAPH_WEIGHTED, 'A')
    final = states[-1]
    assert final['action'] == 'done'
    dist = final['dist']
    assert dist['A'] == 0
    assert dist['D'] == 2   # A→D
    assert dist['B'] == 4   # A→B
    assert dist['E'] == 5   # A→D→E


# ── AVL Tree ───────────────────────────────────────────────────────

def test_avl_insert_states():
    states = avl_insert([10, 20, 30])
    assert states[0]['action'] == 'initial'
    assert states[-1]['action'] == 'done'
    assert states[-1]['root'] is not None

def test_avl_rotation_triggered():
    # Inserting [10, 20, 30] should trigger an LL/RR rotation
    states = avl_insert([10, 20, 30])
    rotations = [s for s in states if s.get('last_rotation')]
    assert len(rotations) > 0


# ── Fibonacci DP ───────────────────────────────────────────────────

def test_fibonacci_dp():
    states = fibonacci_dp(10)
    assert states[-1]['action'] == 'done'
    # F(10) = 55
    dp = states[-1]['dp']
    flat = dp if isinstance(dp[0], int) else dp[0]
    assert flat[10] == 55


# ── LCS ────────────────────────────────────────────────────────────

def test_lcs_dp():
    states = lcs_dp('ABCBDAB', 'BDCABA')
    final_dp = states[-1]['dp']
    # LCS length of ABCBDAB and BDCABA is 4
    assert final_dp[-1][-1] == 4


# ── Knapsack ───────────────────────────────────────────────────────

def test_knapsack_dp():
    states = knapsack_dp([2, 3, 4, 5], [3, 4, 5, 6], 8)
    final_dp = states[-1]['dp']
    assert final_dp[-1][-1] == 10


# ── N-Queens ───────────────────────────────────────────────────────

def test_n_queens_4():
    states = n_queens(4)
    solutions = [s for s in states if s['action'] == 'solution']
    assert len(solutions) == 2   # 4-Queens has 2 solutions

def test_n_queens_has_backtrack():
    states = n_queens(4)
    actions = [s['action'] for s in states]
    assert 'backtrack' in actions


# ── State Generator Agent ──────────────────────────────────────────

def test_agent_bubble_sort():
    agent = StateGeneratorAgent()
    result = agent.run('bubble-sort', {'array': [3, 1, 2]})
    assert result.algorithm == 'bubble-sort'
    assert result.total_steps > 0
    assert result.states[-1]['array'] == [1, 2, 3]

def test_agent_dijkstra():
    agent = StateGeneratorAgent()
    result = agent.run('dijkstra')
    assert result.algorithm == 'dijkstra'
    assert result.total_steps > 0

def test_agent_unknown_algorithm():
    agent = StateGeneratorAgent()
    result = agent.run('unknown-algo')
    assert result.states[0]['action'] == 'error'

def test_agent_tower_of_hanoi():
    agent = StateGeneratorAgent()
    result = agent.run('tower-of-hanoi', {'disks': 3})
    assert result.states[-1]['pegs']['C'] == [3, 2, 1]
