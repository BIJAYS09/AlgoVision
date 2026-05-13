// components/panels/AlgorithmPanel.tsx
import React from "react";

interface Props {
  name: string;
  category: string;
  timeComplexity: string;
  spaceComplexity: string;
  pseudocode: string[];
}

export const AlgorithmPanel: React.FC<Props> = ({
  name, category, timeComplexity, spaceComplexity, pseudocode,
}) => (
  <div className="flex flex-col gap-3">
    <div>
      <h2 className="text-base font-medium text-gray-900">{name}</h2>
      <p className="text-xs text-gray-400">{category}</p>
    </div>

    <div className="grid grid-cols-2 gap-2">
      {[["Time", timeComplexity], ["Space", spaceComplexity]].map(([label, val]) => (
        <div key={label} className="bg-gray-50 rounded-lg p-2 text-center">
          <div className="text-xs text-gray-400 mb-1">{label}</div>
          <div className="font-mono text-xs font-medium text-gray-800">{val}</div>
        </div>
      ))}
    </div>

    <div>
      <div className="text-xs font-medium text-gray-400 mb-1 tracking-wider">PSEUDOCODE</div>
      <div className="bg-gray-50 rounded-lg p-3">
        {pseudocode.map((line, i) => (
          <div key={i} className="font-mono text-xs text-gray-800 leading-relaxed whitespace-pre">
            {line}
          </div>
        ))}
      </div>
    </div>
  </div>
);
