// components/graphs/GraphVisualizer.tsx
// Renders BFS, DFS, and Dijkstra graph visualizations using SVG + D3-inspired layout
import React from "react";

interface Node {
  id: string;
  x: number;
  y: number;
}

interface Edge {
  from: string;
  to: string;
  weight?: number;
}

interface GraphState {
  visited?: string[];
  current?: string | null;
  edges?: string[];           // "A-B" format
  finalized?: string[];
  dist?: Record<string, number | string>;
  queue?: string[];
  stack?: string[];
}

interface Props {
  state: GraphState | null;
  algorithm: "bfs" | "dfs" | "dijkstra";
}

// Fixed node positions for our demo graph
const NODES: Node[] = [
  { id: "A", x: 55,  y: 55  },
  { id: "B", x: 200, y: 35  },
  { id: "C", x: 335, y: 60  },
  { id: "D", x: 125, y: 148 },
  { id: "E", x: 262, y: 142 },
  { id: "F", x: 382, y: 148 },
  { id: "G", x: 182, y: 240 },
  { id: "H", x: 322, y: 232 },
];

const EDGES: Edge[] = [
  { from: "A", to: "B", weight: 4 },
  { from: "A", to: "D", weight: 2 },
  { from: "B", to: "C", weight: 3 },
  { from: "B", to: "E", weight: 5 },
  { from: "C", to: "F", weight: 2 },
  { from: "D", to: "E", weight: 3 },
  { from: "D", to: "G", weight: 6 },
  { from: "E", to: "F", weight: 1 },
  { from: "E", to: "H", weight: 4 },
  { from: "F", to: "H", weight: 3 },
  { from: "G", to: "H", weight: 2 },
];

const nodePos = Object.fromEntries(NODES.map((n) => [n.id, { x: n.x, y: n.y }]));

const getNodeColor = (id: string, state: GraphState): string => {
  if (!state) return "#7F77DD";
  if (id === state.current) return "#D85A30";
  if (state.finalized?.includes(id) || state.visited?.includes(id)) return "#1D9E75";
  return "#7F77DD";
};

const isEdgeUsed = (edge: Edge, usedEdges: string[]): boolean =>
  usedEdges.includes(`${edge.from}-${edge.to}`) ||
  usedEdges.includes(`${edge.to}-${edge.from}`);

export const GraphVisualizer: React.FC<Props> = ({ state, algorithm }) => {
  const usedEdges = state?.edges ?? [];

  return (
    <svg
      viewBox="-10 -10 450 280"
      style={{ width: "100%", height: 260 }}
      aria-label={`${algorithm} graph visualization`}
    >
      {/* Edges */}
      {EDGES.map((edge, i) => {
        const a = nodePos[edge.from];
        const b = nodePos[edge.to];
        const used = isEdgeUsed(edge, usedEdges);
        const mx = (a.x + b.x) / 2;
        const my = (a.y + b.y) / 2;

        return (
          <g key={i}>
            <line
              x1={a.x} y1={a.y} x2={b.x} y2={b.y}
              stroke={used ? "#1D9E75" : "#ccc"}
              strokeWidth={used ? 2.5 : 1.5}
              strokeDasharray={used ? undefined : "4,3"}
              opacity={used ? 1 : 0.6}
            />
            {algorithm === "dijkstra" && (
              <text
                x={mx} y={my - 5}
                textAnchor="middle"
                fontSize={9}
                fill="#888"
                fontFamily="monospace"
              >
                {edge.weight}
              </text>
            )}
          </g>
        );
      })}

      {/* Nodes */}
      {NODES.map((node) => {
        const color = getNodeColor(node.id, state ?? {});
        const distVal = state?.dist?.[node.id];

        return (
          <g key={node.id}>
            <circle
              cx={node.x} cy={node.y} r={18}
              fill={color}
              stroke="white" strokeWidth={2.5}
            />
            <text
              x={node.x} y={node.y + 1}
              textAnchor="middle"
              dominantBaseline="middle"
              fontSize={12} fontWeight={500} fill="white"
            >
              {node.id}
            </text>
            {algorithm === "dijkstra" && (
              <text
                x={node.x} y={node.y + 30}
                textAnchor="middle"
                fontSize={9} fill="#555"
                fontFamily="monospace"
              >
                {distVal === undefined ? "∞" : distVal}
              </text>
            )}
          </g>
        );
      })}

      {/* Legend */}
      {[
        { color: "#7F77DD", label: "Unvisited" },
        { color: "#D85A30", label: "Current" },
        { color: "#1D9E75", label: "Visited" },
      ].map(({ color, label }, i) => (
        <g key={label} transform={`translate(${10 + i * 100}, 258)`}>
          <circle r={5} fill={color} />
          <text x={10} y={4} fontSize={9} fill="#888">{label}</text>
        </g>
      ))}
    </svg>
  );
};
