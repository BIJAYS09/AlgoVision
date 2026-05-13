// hooks/useAnimationEngine.ts
// Deterministic frontend animation engine.
// AI generates execution states → this hook animates them.

import { useState, useEffect, useRef, useCallback } from "react";

export interface AnimationState {
  step: number;
  totalSteps: number;
  currentState: Record<string, unknown> | null;
  isPlaying: boolean;
  speed: number;
  progress: number;
}

export interface AnimationControls {
  play: () => void;
  pause: () => void;
  restart: () => void;
  stepForward: () => void;
  stepBackward: () => void;
  setSpeed: (speed: number) => void;
  seekTo: (step: number) => void;
}

export function useAnimationEngine(
  states: Record<string, unknown>[]
): [AnimationState, AnimationControls] {
  const [step, setStep] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);
  const [speed, setSpeedState] = useState(2);
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null);

  const totalSteps = states.length;
  const currentState = states[step] ?? null;
  const progress = totalSteps > 1 ? (step / (totalSteps - 1)) * 100 : 0;

  // Auto-advance when playing
  useEffect(() => {
    if (isPlaying) {
      timerRef.current = setInterval(() => {
        setStep((s) => {
          if (s >= totalSteps - 1) {
            setIsPlaying(false);
            return s;
          }
          return s + 1;
        });
      }, 1000 / speed);
    }
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [isPlaying, speed, totalSteps]);

  const controls: AnimationControls = {
    play: useCallback(() => setIsPlaying(true), []),
    pause: useCallback(() => setIsPlaying(false), []),
    restart: useCallback(() => {
      setIsPlaying(false);
      setStep(0);
    }, []),
    stepForward: useCallback(() => {
      setIsPlaying(false);
      setStep((s) => Math.min(s + 1, totalSteps - 1));
    }, [totalSteps]),
    stepBackward: useCallback(() => {
      setIsPlaying(false);
      setStep((s) => Math.max(s - 1, 0));
    }, []),
    setSpeed: useCallback((s: number) => setSpeedState(s), []),
    seekTo: useCallback((s: number) => {
      setIsPlaying(false);
      setStep(Math.max(0, Math.min(s, totalSteps - 1)));
    }, [totalSteps]),
  };

  return [
    { step, totalSteps, currentState, isPlaying, speed, progress },
    controls,
  ];
}
