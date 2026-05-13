// animations/animationDSL.ts
// Universal Animation DSL — Frontend only understands these primitives.
// AI generates execution states → this maps them to animation instructions.

export type AnimationAction =
  | 'compare'
  | 'swap'
  | 'merge'
  | 'place'
  | 'move_disk'
  | 'visit'
  | 'enqueue'
  | 'dequeue'
  | 'highlight_edge'
  | 'update_dist'
  | 'lock'
  | 'highlight'
  | 'recurse'
  | 'partition'
  | 'pivot'
  | 'init'
  | 'done'

export type AnimationColor =
  | 'default'   // #7F77DD purple
  | 'compare'   // #BA7517 amber
  | 'swap'      // #D85A30 orange-red
  | 'success'   // #1D9E75 green
  | 'info'      // #378ADD blue
  | 'warning'   // #BA7517 amber
  | 'danger'    // #D85A30 orange-red

export interface AnimationInstruction {
  step: number
  action: AnimationAction
  color: AnimationColor
  description: string
  duration?: number   // ms, default 300
  data: Record<string, unknown>
}

export const ACTION_COLORS: Record<AnimationAction, AnimationColor> = {
  compare:       'warning',
  swap:          'danger',
  merge:         'info',
  place:         'success',
  move_disk:     'info',
  visit:         'success',
  enqueue:       'info',
  dequeue:       'warning',
  highlight_edge:'info',
  update_dist:   'success',
  lock:          'success',
  highlight:     'warning',
  recurse:       'info',
  partition:     'success',
  pivot:         'danger',
  init:          'default',
  done:          'success',
}

export const COLOR_HEX: Record<AnimationColor, string> = {
  default: '#7F77DD',
  compare: '#BA7517',
  swap:    '#D85A30',
  success: '#1D9E75',
  info:    '#378ADD',
  warning: '#BA7517',
  danger:  '#D85A30',
}

export function getActionColor(action: AnimationAction): string {
  const color = ACTION_COLORS[action] ?? 'default'
  return COLOR_HEX[color]
}

export function getAnimationDuration(action: AnimationAction, speed: number): number {
  const BASE_DURATIONS: Partial<Record<AnimationAction, number>> = {
    swap:      400,
    move_disk: 500,
    merge:     350,
    compare:   200,
    visit:     300,
  }
  const base = BASE_DURATIONS[action] ?? 300
  return base / Math.max(speed, 0.1)
}
