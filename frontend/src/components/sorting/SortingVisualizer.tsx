// components/sorting/BubbleSortVisualizer.tsx
// Also used for Merge Sort and Quick Sort (generic bar chart visualizer)
import React from "react";
import { motion, AnimatePresence } from "framer-motion";

interface SortState {
  array: number[];
  indices?: number[];      // currently highlighted indices
  sorted_indices?: number[]; // finalized indices
  pivot_index?: number;
  merging?: number[];
}

interface Props {
  state: SortState | null;
  algorithm: "bubble-sort" | "merge-sort" | "quick-sort";
}

const getBarColor = (
  index: number,
  state: SortState,
  algorithm: string
): string => {
  const { indices = [], sorted_indices = [], pivot_index, merging = [] } = state;

  if (sorted_indices.includes(index)) return "#1D9E75"; // green: sorted
  if (algorithm === "quick-sort" && pivot_index === index) return "#D85A30"; // orange: pivot
  if (algorithm === "merge-sort" && merging.includes(index)) return "#0F6E56"; // teal: merging region
  if (indices.includes(index)) return algorithm === "merge-sort" ? "#BA7517" : "#D85A30"; // comparing/swapping
  return "#7F77DD"; // purple: default
};

export const SortingVisualizer: React.FC<Props> = ({ state, algorithm }) => {
  if (!state) return null;
  const { array } = state;
  const maxVal = Math.max(...array, 1);
  const barWidth = Math.max(14, Math.floor(340 / array.length) - 4);

  return (
    <div className="flex flex-col items-center gap-3">
      <div className="flex items-end justify-center gap-1" style={{ height: 160 }}>
        <AnimatePresence>
          {array.map((val, i) => (
            <motion.div
              key={i}
              className="flex flex-col items-center gap-1"
              layout
              transition={{ type: "spring", stiffness: 300, damping: 30 }}
            >
              <span className="font-mono text-xs text-gray-400">{val}</span>
              <motion.div
                style={{
                  width: barWidth,
                  height: Math.max(6, (val / maxVal) * 140),
                  background: getBarColor(i, state, algorithm),
                  borderRadius: "3px 3px 0 0",
                }}
                animate={{ height: Math.max(6, (val / maxVal) * 140) }}
                transition={{ duration: 0.2 }}
              />
            </motion.div>
          ))}
        </AnimatePresence>
      </div>

      {/* Legend */}
      <div className="flex items-center gap-4 flex-wrap justify-center">
        {[
          ["#7F77DD", "Default"],
          ["#D85A30", algorithm === "quick-sort" ? "Pivot / Compare" : "Comparing / Swap"],
          ["#1D9E75", "Sorted"],
          ...(algorithm === "merge-sort" ? [["#0F6E56", "Merging region"], ["#BA7517", "Comparing"]] : []),
        ].map(([color, label]) => (
          <div key={label} className="flex items-center gap-1.5">
            <div className="w-2.5 h-2.5 rounded-sm" style={{ background: color }} />
            <span className="text-xs text-gray-400">{label}</span>
          </div>
        ))}
      </div>
    </div>
  );
};
