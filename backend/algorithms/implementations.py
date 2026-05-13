"""
algorithms/implementations.py
Pure Python algorithm implementations used by the State Generator.
These are deterministic — no LLM involved. Fast, reliable, testable.
"""
from typing import List, Dict, Any, Set
import copy


# ─── Bubble Sort ──────────────────────────────────────────────────────────────

def bubble_sort(arr: List[int]) -> List[Dict[str, Any]]:
    a = arr[:]
    states: List[Dict[str, Any]] = []
    n = len(a)
    sorted_set: Set[int] = set()

    states.append({
        "step": 0, "action": "initial", "array": a[:],
        "indices": [], "sorted_indices": [],
        "description": f"Initial array: {a}"
    })

    for i in range(n - 1):
        for j in range(n - i - 1):
            states.append({
                "step": len(states), "action": "compare",
                "array": a[:], "indices": [j, j + 1],
                "sorted_indices": sorted(sorted_set),
                "description": f"Compare a[{j}]={a[j]} and a[{j+1}]={a[j+1]}"
            })
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                states.append({
                    "step": len(states), "action": "swap",
                    "array": a[:], "indices": [j, j + 1],
                    "sorted_indices": sorted(sorted_set),
                    "description": f"Swap → a[{j}]={a[j]}, a[{j+1}]={a[j+1]}"
                })
        sorted_set.add(n - 1 - i)
        states.append({
            "step": len(states), "action": "sorted-element",
            "array": a[:], "indices": [],
            "sorted_indices": sorted(sorted_set),
            "description": f"{a[n-1-i]} placed in final position"
        })

    sorted_set.add(0)
    states.append({
        "step": len(states), "action": "done",
        "array": a[:], "indices": [],
        "sorted_indices": sorted(sorted_set),
        "description": f"Sorting complete! Result: {a}"
    })
    return states


# ─── Merge Sort ───────────────────────────────────────────────────────────────

def merge_sort(arr: List[int]) -> List[Dict[str, Any]]:
    a = arr[:]
    states: List[Dict[str, Any]] = []

    states.append({
        "step": 0, "action": "initial", "array": a[:],
        "left": None, "right": None, "merging": [],
        "description": f"Initial array: {a}"
    })

    def _merge_sort(buf: List[int], l: int, r: int):
        if l >= r:
            return
        m = (l + r) // 2
        _merge_sort(buf, l, m)
        _merge_sort(buf, m + 1, r)

        left_part  = buf[l:m + 1]
        right_part = buf[m + 1:r + 1]
        merging_range = list(range(l, r + 1))

        states.append({
            "step": len(states), "action": "merge-start",
            "array": a[:], "left": l, "right": r, "mid": m,
            "merging": merging_range,
            "description": f"Merging subarrays indices [{l}..{m}] and [{m+1}..{r}]"
        })

        i = j = 0
        k = l
        while i < len(left_part) and j < len(right_part):
            states.append({
                "step": len(states), "action": "compare",
                "array": a[:], "indices": [l + i, m + 1 + j],
                "merging": merging_range,
                "description": f"Compare {left_part[i]} ≤ {right_part[j]}? → take {min(left_part[i], right_part[j])}"
            })
            if left_part[i] <= right_part[j]:
                buf[k] = left_part[i]; i += 1
            else:
                buf[k] = right_part[j]; j += 1
            a[k] = buf[k]
            states.append({
                "step": len(states), "action": "place",
                "array": a[:], "index": k,
                "merging": merging_range,
                "description": f"Placed {a[k]} at index {k}"
            })
            k += 1

        while i < len(left_part):
            buf[k] = left_part[i]; a[k] = buf[k]; i += 1; k += 1
        while j < len(right_part):
            buf[k] = right_part[j]; a[k] = buf[k]; j += 1; k += 1

        states.append({
            "step": len(states), "action": "merged",
            "array": a[:], "left": l, "right": r, "merging": [],
            "description": f"Merged segment [{l}..{r}]: {a[l:r+1]}"
        })

    _merge_sort(a, 0, len(a) - 1)
    states.append({
        "step": len(states), "action": "done",
        "array": a[:], "sorted_indices": list(range(len(a))),
        "description": f"Sorting complete! Result: {a}"
    })
    return states


# ─── Quick Sort ───────────────────────────────────────────────────────────────

def quick_sort(arr: List[int]) -> List[Dict[str, Any]]:
    a = arr[:]
    states: List[Dict[str, Any]] = []
    sorted_set: Set[int] = set()

    states.append({
        "step": 0, "action": "initial", "array": a[:],
        "sorted_indices": [], "pivot_index": None,
        "description": f"Initial array: {a}"
    })

    def _qs(buf: List[int], lo: int, hi: int):
        if lo >= hi:
            if lo == hi:
                sorted_set.add(lo)
            return
        pivot_val = buf[hi]
        states.append({
            "step": len(states), "action": "pivot",
            "array": a[:], "pivot_index": hi,
            "sorted_indices": sorted(sorted_set),
            "description": f"Pivot = {pivot_val} at index {hi}"
        })
        i = lo - 1
        for j in range(lo, hi):
            states.append({
                "step": len(states), "action": "compare",
                "array": a[:], "indices": [j, hi],
                "pivot_index": hi, "sorted_indices": sorted(sorted_set),
                "description": f"Compare {buf[j]} ≤ {pivot_val}?"
            })
            if buf[j] <= pivot_val:
                i += 1
                buf[i], buf[j] = buf[j], buf[i]
                a[i], a[j] = buf[i], buf[j]
                if i != j:
                    states.append({
                        "step": len(states), "action": "swap",
                        "array": a[:], "indices": [i, j],
                        "pivot_index": hi, "sorted_indices": sorted(sorted_set),
                        "description": f"Swap a[{i}]={a[i]} ↔ a[{j}]={a[j]}"
                    })
        buf[i + 1], buf[hi] = buf[hi], buf[i + 1]
        a[i + 1], a[hi] = buf[i + 1], buf[hi]
        sorted_set.add(i + 1)
        states.append({
            "step": len(states), "action": "partition",
            "array": a[:], "pivot_index": i + 1,
            "sorted_indices": sorted(sorted_set),
            "description": f"Pivot {pivot_val} placed at index {i+1} — final position"
        })
        _qs(buf, lo, i)
        _qs(buf, i + 2, hi)

    _qs(a, 0, len(a) - 1)
    for k in range(len(a)):
        sorted_set.add(k)
    states.append({
        "step": len(states), "action": "done",
        "array": a[:], "sorted_indices": sorted(sorted_set), "pivot_index": None,
        "description": f"Sorting complete! Result: {a}"
    })
    return states


# ─── Tower of Hanoi ───────────────────────────────────────────────────────────

def tower_of_hanoi(n: int) -> List[Dict[str, Any]]:
    pegs: Dict[str, List[int]] = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }
    states: List[Dict[str, Any]] = []

    states.append({
        "step": 0, "action": "initial",
        "pegs": copy.deepcopy(pegs), "last_move": None,
        "description": f"{n} disks on peg A. Goal: move all to peg C using peg B."
    })

    def _hanoi(num: int, src: str, dst: str, aux: str):
        if num == 1:
            disk = pegs[src].pop()
            pegs[dst].append(disk)
            states.append({
                "step": len(states), "action": "move_disk",
                "disk": disk, "from": src, "to": dst,
                "pegs": copy.deepcopy(pegs),
                "last_move": {"disk": disk, "from": src, "to": dst},
                "description": f"Move disk {disk}: {src} → {dst}"
            })
            return
        _hanoi(num - 1, src, aux, dst)
        disk = pegs[src].pop()
        pegs[dst].append(disk)
        states.append({
            "step": len(states), "action": "move_disk",
            "disk": disk, "from": src, "to": dst,
            "pegs": copy.deepcopy(pegs),
            "last_move": {"disk": disk, "from": src, "to": dst},
            "description": f"Move disk {disk}: {src} → {dst}"
        })
        _hanoi(num - 1, aux, dst, src)

    _hanoi(n, "A", "C", "B")
    states.append({
        "step": len(states), "action": "done",
        "pegs": copy.deepcopy(pegs), "last_move": None,
        "description": f"Done! All {n} disks moved to peg C in {len(states) - 1} moves."
    })
    return states


# ─── BFS ─────────────────────────────────────────────────────────────────────

def bfs(graph: Dict[str, List[str]], start: str) -> List[Dict[str, Any]]:
    from collections import deque
    states: List[Dict[str, Any]] = []
    visited: List[str] = []
    visited_set: Set[str] = set()
    queue: deque = deque([start])
    visited_set.add(start)
    edges_used: List[str] = []

    states.append({
        "step": 0, "action": "initial",
        "visited": [], "queue": [start],
        "current": None, "edges": [],
        "description": f"Start BFS from node {start}. Queue: [{start}]"
    })

    while queue:
        node = queue.popleft()
        visited.append(node)
        states.append({
            "step": len(states), "action": "dequeue",
            "visited": list(visited), "queue": list(queue),
            "current": node, "edges": list(edges_used),
            "description": f"Dequeue {node}. Explore neighbors: {sorted(graph.get(node, []))}"
        })
        for nbr in sorted(graph.get(node, [])):
            if nbr not in visited_set:
                visited_set.add(nbr)
                queue.append(nbr)
                edges_used.append(f"{node}-{nbr}")
                states.append({
                    "step": len(states), "action": "visit",
                    "visited": list(visited), "queue": list(queue),
                    "current": node, "edges": list(edges_used),
                    "description": f"Visit {nbr} via {node}. Queue: [{', '.join(queue)}]"
                })

    states.append({
        "step": len(states), "action": "done",
        "visited": list(visited), "queue": [],
        "current": None, "edges": list(edges_used),
        "description": f"BFS complete! Order: {' → '.join(visited)}"
    })
    return states


# ─── DFS ─────────────────────────────────────────────────────────────────────

def dfs(graph: Dict[str, List[str]], start: str) -> List[Dict[str, Any]]:
    states: List[Dict[str, Any]] = []
    visited: List[str] = []
    visited_set: Set[str] = set()
    stack: List[str] = [start]
    edges_used: List[str] = []

    states.append({
        "step": 0, "action": "initial",
        "visited": [], "stack": list(stack),
        "current": None, "edges": [],
        "description": f"Start DFS from node {start}. Stack: [{start}]"
    })

    while stack:
        node = stack.pop()
        if node in visited_set:
            continue
        visited_set.add(node)
        visited.append(node)
        states.append({
            "step": len(states), "action": "visit",
            "visited": list(visited), "stack": list(stack),
            "current": node, "edges": list(edges_used),
            "description": f"Visit {node}"
        })
        for nbr in sorted(graph.get(node, []), reverse=True):
            if nbr not in visited_set:
                stack.append(nbr)
                edges_used.append(f"{node}-{nbr}")
        states.append({
            "step": len(states), "action": "push",
            "visited": list(visited), "stack": list(stack),
            "current": node, "edges": list(edges_used),
            "description": f"Push unvisited neighbors. Stack: [{', '.join(stack)}]"
        })

    states.append({
        "step": len(states), "action": "done",
        "visited": list(visited), "stack": [],
        "current": None, "edges": list(edges_used),
        "description": f"DFS complete! Order: {' → '.join(visited)}"
    })
    return states


# ─── Dijkstra ─────────────────────────────────────────────────────────────────

def dijkstra(graph: Dict[str, List[Dict]], start: str) -> List[Dict[str, Any]]:
    import heapq
    INF = float("inf")
    nodes = list(graph.keys())
    dist = {n: 0 if n == start else INF for n in nodes}
    prev: Dict[str, Any] = {n: None for n in nodes}
    pq = [(0, start)]
    finalized: Set[str] = set()
    edges_used: List[str] = []
    states: List[Dict[str, Any]] = []

    def fmt(d: float) -> Any:
        return d if d != INF else "∞"

    states.append({
        "step": 0, "action": "initial",
        "dist": {k: fmt(v) for k, v in dist.items()},
        "finalized": [], "current": None, "edges": [],
        "description": f"Init distances: dist[{start}]=0, all others=∞"
    })

    while pq:
        d, u = heapq.heappop(pq)
        if u in finalized:
            continue
        finalized.add(u)
        states.append({
            "step": len(states), "action": "finalize",
            "dist": {k: fmt(v) for k, v in dist.items()},
            "finalized": sorted(finalized), "current": u, "edges": list(edges_used),
            "description": f"Finalize {u} (shortest dist = {dist[u]})"
        })
        for edge in graph.get(u, []):
            v, w = edge["node"], edge["weight"]
            if v not in finalized:
                new_d = dist[u] + w
                states.append({
                    "step": len(states), "action": "relax",
                    "dist": {k: fmt(v2) for k, v2 in dist.items()},
                    "checking": [u, v], "finalized": sorted(finalized), "edges": list(edges_used),
                    "description": f"Relax edge {u}→{v}: {dist[u]}+{w}={new_d} vs current={fmt(dist[v])}"
                })
                if new_d < dist[v]:
                    dist[v] = new_d
                    prev[v] = u
                    edges_used = [e for e in edges_used if not e.endswith(f"-{v}")]
                    edges_used.append(f"{u}-{v}")
                    heapq.heappush(pq, (new_d, v))
                    states.append({
                        "step": len(states), "action": "update_dist",
                        "dist": {k: fmt(v2) for k, v2 in dist.items()},
                        "updated": v, "finalized": sorted(finalized), "edges": list(edges_used),
                        "description": f"Update! dist[{v}]={new_d} via {u}"
                    })

    states.append({
        "step": len(states), "action": "done",
        "dist": {k: fmt(v) for k, v in dist.items()},
        "finalized": sorted(finalized), "current": None, "edges": list(edges_used),
        "description": "Dijkstra complete! " + ", ".join(f"{k}={fmt(v)}" for k, v in dist.items())
    })
    return states
