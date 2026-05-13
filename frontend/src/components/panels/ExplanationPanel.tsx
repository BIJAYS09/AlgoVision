// components/panels/ExplanationPanel.tsx
import React from "react";

interface Props {
  stepDescription: string;
  explanation: string;
  keyInsight?: string;
  onExplain: () => void;
  loading: boolean;
}

export const ExplanationPanel: React.FC<Props> = ({
  stepDescription, explanation, keyInsight, onExplain, loading,
}) => (
  <div className="flex flex-col gap-3">
    {stepDescription && (
      <div className="bg-gray-50 rounded-lg p-3">
        <div className="text-xs font-medium text-gray-400 mb-1 tracking-wider">CURRENT STEP</div>
        <p className="text-xs text-gray-700 leading-relaxed">{stepDescription}</p>
      </div>
    )}

    {explanation ? (
      <div className="flex flex-col gap-2">
        <p className="text-xs text-gray-600 leading-relaxed">{explanation}</p>
        {keyInsight && (
          <div className="bg-blue-50 border border-blue-100 rounded-lg p-2">
            <span className="text-xs font-medium text-blue-700">Key insight: </span>
            <span className="text-xs text-blue-600">{keyInsight}</span>
          </div>
        )}
      </div>
    ) : (
      <button
        onClick={onExplain}
        disabled={loading}
        className="w-full text-xs py-2 px-3 rounded-lg border border-gray-200 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed text-gray-600"
      >
        {loading ? "Generating explanation..." : "✨ Explain this step with AI ↗"}
      </button>
    )}
  </div>
);
