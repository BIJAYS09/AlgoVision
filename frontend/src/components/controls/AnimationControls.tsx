// components/controls/AnimationControls.tsx
import React from "react";
import type { AnimationControls, AnimationState } from "../../hooks/useAnimationEngine";

interface Props {
  state: AnimationState;
  controls: AnimationControls;
}

export const AnimationControlBar: React.FC<Props> = ({ state, controls }) => {
  const { step, totalSteps, isPlaying, speed, progress } = state;

  return (
    <div className="flex flex-col gap-3">
      {/* Progress bar */}
      <div className="w-full h-1 bg-gray-200 rounded-full overflow-hidden">
        <div
          className="h-full bg-blue-500 rounded-full transition-all duration-200"
          style={{ width: `${progress}%` }}
        />
      </div>

      <div className="flex items-center justify-between text-xs text-gray-400">
        <span>Step {step + 1} / {totalSteps}</span>
        <span>{Math.round(progress)}%</span>
      </div>

      {/* Playback controls */}
      <div className="flex items-center justify-center gap-2">
        <button
          onClick={controls.restart}
          className="p-2 rounded-lg border border-gray-200 hover:bg-gray-50"
          title="Restart"
        >
          ⏮
        </button>
        <button
          onClick={controls.stepBackward}
          className="p-2 rounded-lg border border-gray-200 hover:bg-gray-50"
          title="Step Back"
        >
          ◀
        </button>
        <button
          onClick={isPlaying ? controls.pause : controls.play}
          className="px-4 py-2 rounded-lg bg-blue-600 text-white hover:bg-blue-700"
          title={isPlaying ? "Pause" : "Play"}
        >
          {isPlaying ? "⏸" : "▶"}
        </button>
        <button
          onClick={controls.stepForward}
          className="p-2 rounded-lg border border-gray-200 hover:bg-gray-50"
          title="Step Forward"
        >
          ▶
        </button>
        <button
          onClick={() => controls.seekTo(totalSteps - 1)}
          className="p-2 rounded-lg border border-gray-200 hover:bg-gray-50"
          title="Jump to End"
        >
          ⏭
        </button>
      </div>

      {/* Speed slider */}
      <div className="flex items-center gap-3">
        <span className="text-xs text-gray-400">Speed</span>
        <input
          type="range"
          min={0.5}
          max={8}
          step={0.5}
          value={speed}
          onChange={(e) => controls.setSpeed(Number(e.target.value))}
          className="flex-1"
        />
        <span className="text-xs text-gray-500 w-8">{speed}×</span>
      </div>
    </div>
  );
};
