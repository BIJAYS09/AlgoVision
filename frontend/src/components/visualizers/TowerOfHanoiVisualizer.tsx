// components/visualizers/TowerOfHanoiVisualizer.tsx
import React from "react";
import { motion } from "framer-motion";

interface HanoiState {
  pegs: { A: number[]; B: number[]; C: number[] };
  last_move?: { disk: number; from: string; to: string } | null;
}

interface Props {
  state: HanoiState | null;
  numDisks: number;
}

const DISK_COLORS = [
  "#7F77DD", "#1D9E75", "#D85A30", "#378ADD", "#BA7517", "#D4537E",
];

export const TowerOfHanoiVisualizer: React.FC<Props> = ({ state, numDisks }) => {
  if (!state?.pegs) return null;

  const getDiskWidth = (disk: number): string => {
    const minPct = 20;
    const maxPct = 90;
    const pct = minPct + ((disk - 1) / Math.max(numDisks - 1, 1)) * (maxPct - minPct);
    return `${pct}%`;
  };

  return (
    <div style={{ display: "flex", height: 200, gap: 8, padding: "0 4px" }}>
      {(["A", "B", "C"] as const).map((peg) => {
        const disks = [...(state.pegs[peg] ?? [])].reverse();

        return (
          <div
            key={peg}
            style={{
              flex: 1,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
            }}
          >
            {/* Peg label */}
            <span style={{ fontSize: 12, fontWeight: 500, color: "#888", paddingTop: 4 }}>
              Peg {peg}
            </span>

            {/* Peg structure */}
            <div style={{ flex: 1, position: "relative", width: "100%", marginTop: 6 }}>
              {/* Pole */}
              <div style={{
                position: "absolute", left: "50%", transform: "translateX(-50%)",
                top: 0, bottom: 18, width: 4,
                background: "#ccc", borderRadius: 2,
              }} />

              {/* Base */}
              <div style={{
                position: "absolute", left: "6%", right: "6%", bottom: 0,
                height: 6, background: "#bbb", borderRadius: 3,
              }} />

              {/* Disks */}
              <div style={{
                position: "absolute", bottom: 6, left: 0, right: 0,
                display: "flex", flexDirection: "column",
                alignItems: "center", gap: 2, zIndex: 2,
              }}>
                {disks.map((diskNum) => {
                  const isJustMoved =
                    state.last_move?.disk === diskNum &&
                    state.last_move?.to === peg;

                  return (
                    <motion.div
                      key={diskNum}
                      layout
                      transition={{ type: "spring", stiffness: 250, damping: 25 }}
                      style={{
                        width: getDiskWidth(diskNum),
                        height: 18,
                        background: DISK_COLORS[(diskNum - 1) % DISK_COLORS.length],
                        borderRadius: 4,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        outline: isJustMoved ? "2px solid white" : "none",
                        outlineOffset: 1,
                      }}
                    >
                      <span style={{ fontSize: 10, color: "white", fontWeight: 500 }}>
                        {diskNum}
                      </span>
                    </motion.div>
                  );
                })}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
};
