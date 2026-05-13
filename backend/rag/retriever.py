"""
RAG Retriever
─────────────
Instead of making the LLM invent algorithms every time,
use algorithm templates, pseudocode, execution examples, and explanations.

Benefits: more reliable, fewer hallucinations, cheaper inference, consistent outputs.
"""
import chromadb
from langchain_openai import OpenAIEmbeddings
from typing import Optional

ALGORITHM_DOCS = [
    {"id": "bubble-sort", "content": "Bubble Sort: Compare adjacent elements and swap if out of order. Repeat for each pass. Time: O(n²), Space: O(1). Stable sort. Best for small or nearly sorted arrays."},
    {"id": "merge-sort", "content": "Merge Sort: Divide array in half recursively, then merge sorted halves. Time: O(n log n), Space: O(n). Stable sort. Best for large datasets."},
    {"id": "quick-sort", "content": "Quick Sort: Choose pivot, partition array around pivot, recurse. Time: O(n log n) avg O(n²) worst, Space: O(log n). Not stable. Very fast in practice."},
    {"id": "tower-of-hanoi", "content": "Tower of Hanoi: Move n-1 disks to auxiliary, move largest to target, move n-1 from auxiliary to target. Recursive. Time: O(2^n), Space: O(n). Minimum moves = 2^n - 1."},
    {"id": "bfs", "content": "BFS: Use a queue. Visit node, enqueue all unvisited neighbors. Guarantees shortest path in unweighted graphs. Time: O(V+E), Space: O(V)."},
    {"id": "dfs", "content": "DFS: Use a stack (or recursion). Visit node, push unvisited neighbors. Used for cycle detection, topological sort, connected components. Time: O(V+E), Space: O(V)."},
    {"id": "dijkstra", "content": "Dijkstra: Priority queue, greedily finalize shortest distances. Only works with non-negative weights. Time: O((V+E)logV), Space: O(V). Use Bellman-Ford for negative weights."},
    {"id": "avl-tree", "content": "AVL Tree: Self-balancing BST. Balance factor = height(left) - height(right). Must be -1, 0, or 1. Rotations: LL, RR, LR, RL. Time: O(log n) for insert/delete/search."},
]


class RAGRetriever:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection("algorithms")
        self._initialized = False

    def _initialize(self):
        if self._initialized:
            return
        for doc in ALGORITHM_DOCS:
            try:
                self.collection.add(documents=[doc["content"]], ids=[doc["id"]])
            except Exception:
                pass
        self._initialized = True

    async def retrieve(self, algorithm: str, n_results: int = 2) -> str:
        self._initialize()
        try:
            results = self.collection.query(query_texts=[algorithm], n_results=n_results)
            docs = results.get("documents", [[]])[0]
            return "\n\n".join(docs)
        except Exception:
            return ""
