// animations/variants.ts
// Shared Framer Motion animation variants used across all visualizers

import type { Variants } from 'framer-motion'

export const barVariants: Variants = {
  initial: { scaleY: 0, opacity: 0 },
  animate: { scaleY: 1, opacity: 1, transition: { type: 'spring', stiffness: 300, damping: 25 } },
  exit:    { scaleY: 0, opacity: 0, transition: { duration: 0.15 } },
}

export const swapVariants: Variants = {
  default:  { x: 0,    transition: { type: 'spring', stiffness: 400, damping: 30 } },
  swapping: { x: [0, 10, -10, 0], transition: { duration: 0.35 } },
}

export const nodeVariants: Variants = {
  idle:    { scale: 1,    transition: { duration: 0.2 } },
  active:  { scale: 1.2, transition: { type: 'spring', stiffness: 400 } },
  visited: { scale: 1,    transition: { duration: 0.3 } },
}

export const diskVariants: Variants = {
  initial: { y: -20, opacity: 0 },
  animate: { y: 0, opacity: 1, transition: { type: 'spring', stiffness: 250, damping: 20 } },
}

export const panelVariants: Variants = {
  hidden:  { opacity: 0, y: 8 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.25, ease: 'easeOut' } },
}

export const stepTextVariants: Variants = {
  initial: { opacity: 0, y: -4 },
  animate: { opacity: 1, y: 0,  transition: { duration: 0.2 } },
  exit:    { opacity: 0, y:  4, transition: { duration: 0.15 } },
}
