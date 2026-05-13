// components/trees/AVLTreeVisualizer.tsx
// Phase 4 — AVL Tree visualization using D3 tree layout
import React from 'react'

interface TreeNode {
  value: number
  height: number
  balance: number
  left?: TreeNode
  right?: TreeNode
  x?: number
  y?: number
  highlighted?: boolean
  justInserted?: boolean
  rotated?: boolean
}

interface AVLState {
  root?: TreeNode | null
  action?: string
  description?: string
  lastRotation?: string | null
}

interface Props {
  state: AVLState | null
}

const NODE_R = 20
const H_GAP = 50
const V_GAP = 55

function layoutTree(node: TreeNode | undefined, x: number, y: number, gap: number): void {
  if (!node) return
  node.x = x
  node.y = y
  layoutTree(node.left, x - gap, y + V_GAP, gap / 1.8)
  layoutTree(node.right, x + gap, y + V_GAP, gap / 1.8)
}

function renderEdges(node: TreeNode | undefined): React.ReactNode[] {
  if (!node) return []
  const edges: React.ReactNode[] = []
  if (node.left) {
    edges.push(
      <line key={`e-${node.value}-${node.left.value}`}
        x1={node.x} y1={node.y} x2={node.left.x} y2={node.left.y}
        stroke="#ddd" strokeWidth={1.5} />
    )
    edges.push(...renderEdges(node.left))
  }
  if (node.right) {
    edges.push(
      <line key={`e-${node.value}-${node.right.value}`}
        x1={node.x} y1={node.y} x2={node.right.x} y2={node.right.y}
        stroke="#ddd" strokeWidth={1.5} />
    )
    edges.push(...renderEdges(node.right))
  }
  return edges
}

function renderNodes(node: TreeNode | undefined): React.ReactNode[] {
  if (!node) return []
  const fill = node.justInserted ? '#D85A30'
    : node.rotated ? '#BA7517'
    : node.highlighted ? '#378ADD'
    : '#7F77DD'

  const nodes: React.ReactNode[] = [
    <g key={`n-${node.value}`}>
      <circle cx={node.x} cy={node.y} r={NODE_R} fill={fill} stroke="white" strokeWidth={2} />
      <text x={node.x} y={(node.y ?? 0) + 1} textAnchor="middle"
        dominantBaseline="middle" fontSize={11} fontWeight={500} fill="white">
        {node.value}
      </text>
      <text x={node.x} y={(node.y ?? 0) + NODE_R + 10} textAnchor="middle"
        fontSize={8} fill="#888" fontFamily="monospace">
        bf={node.balance}
      </text>
    </g>
  ]
  return [...nodes, ...renderNodes(node.left), ...renderNodes(node.right)]
}

export const AVLTreeVisualizer: React.FC<Props> = ({ state }) => {
  if (!state?.root) {
    return (
      <div className="flex items-center justify-center h-48 text-sm text-gray-400">
        AVL Tree — Phase 4
      </div>
    )
  }

  layoutTree(state.root, 200, 40, 100)

  return (
    <svg viewBox="0 0 400 280" style={{ width: '100%', height: 260 }}>
      {renderEdges(state.root)}
      {renderNodes(state.root)}
      {state.lastRotation && (
        <text x={10} y={270} fontSize={10} fill="#BA7517" fontFamily="monospace">
          Rotation: {state.lastRotation}
        </text>
      )}
    </svg>
  )
}
