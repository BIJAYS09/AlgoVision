"""
algorithms/avl_tree.py
AVL Tree implementation with state generation for visualization.
Phase 3 — generates insert/rotate states for the frontend.
"""
from typing import List, Dict, Any, Optional
import copy


class AVLNode:
    def __init__(self, value: int):
        self.value  = value
        self.left:   Optional["AVLNode"] = None
        self.right:  Optional["AVLNode"] = None
        self.height: int = 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            "value":  self.value,
            "height": self.height,
            "balance": _balance_factor(self),
            "left":  self.left.to_dict()  if self.left  else None,
            "right": self.right.to_dict() if self.right else None,
        }


def _height(node: Optional[AVLNode]) -> int:
    return node.height if node else 0


def _balance_factor(node: Optional[AVLNode]) -> int:
    if not node:
        return 0
    return _height(node.left) - _height(node.right)


def _update_height(node: AVLNode) -> None:
    node.height = 1 + max(_height(node.left), _height(node.right))


def _rotate_right(y: AVLNode) -> AVLNode:
    x  = y.left
    t2 = x.right
    x.right = y
    y.left  = t2
    _update_height(y)
    _update_height(x)
    return x


def _rotate_left(x: AVLNode) -> AVLNode:
    y  = x.right
    t2 = y.left
    y.left  = x
    x.right = t2
    _update_height(x)
    _update_height(y)
    return y


def avl_insert(values: List[int]) -> List[Dict[str, Any]]:
    """Insert values one by one and record each state."""
    states: List[Dict[str, Any]] = []
    root: Optional[AVLNode] = None

    states.append({
        "step": 0, "action": "initial",
        "root": None, "last_rotation": None,
        "description": f"Empty AVL tree. Will insert: {values}"
    })

    def _insert(node: Optional[AVLNode], val: int) -> AVLNode:
        # Standard BST insert
        if not node:
            return AVLNode(val)
        if val < node.value:
            node.left  = _insert(node.left,  val)
        elif val > node.value:
            node.right = _insert(node.right, val)
        else:
            return node  # duplicate — ignore

        _update_height(node)
        bf = _balance_factor(node)

        rotation = None

        # LL Case
        if bf > 1 and val < node.left.value:
            rotation = "LL — Right Rotate"
            node = _rotate_right(node)

        # RR Case
        elif bf < -1 and val > node.right.value:
            rotation = "RR — Left Rotate"
            node = _rotate_left(node)

        # LR Case
        elif bf > 1 and val > node.left.value:
            rotation = "LR — Left-Right Rotate"
            node.left = _rotate_left(node.left)
            node = _rotate_right(node)

        # RL Case
        elif bf < -1 and val < node.right.value:
            rotation = "RL — Right-Left Rotate"
            node.right = _rotate_right(node.right)
            node = _rotate_left(node)

        return node, rotation  # type: ignore

    for val in values:
        # Insertion step
        states.append({
            "step": len(states), "action": "insert",
            "root": root.to_dict() if root else None,
            "inserting": val, "last_rotation": None,
            "description": f"Inserting {val} into the AVL tree"
        })

        result = _insert(root, val)
        if isinstance(result, tuple):
            root, rotation = result
        else:
            root, rotation = result, None

        states.append({
            "step": len(states),
            "action": "rotated" if rotation else "inserted",
            "root": root.to_dict() if root else None,
            "inserting": val,
            "last_rotation": rotation,
            "description": (
                f"Inserted {val}. Rotation applied: {rotation}"
                if rotation
                else f"Inserted {val}. Tree is balanced (no rotation needed)"
            )
        })

    states.append({
        "step": len(states), "action": "done",
        "root": root.to_dict() if root else None,
        "last_rotation": None,
        "description": f"AVL Tree complete with {len(values)} nodes. Height = {_height(root)}"
    })
    return states
