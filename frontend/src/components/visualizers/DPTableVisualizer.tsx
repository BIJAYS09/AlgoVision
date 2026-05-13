// components/visualizers/DPTableVisualizer.tsx
// Dynamic Programming table visualizer — renders the DP grid with highlights
import React from 'react'

interface DPState {
  dp: number[][]   // 2D table (LCS / Knapsack) OR 1D array (Fibonacci)
  current?: [number, number] | null
  action?: string
  s1?: string
  s2?: string
  description?: string
}

interface Props {
  state: DPState | null
  mode: 'fibonacci' | 'lcs' | 'knapsack'
}

// ── 1-D Fibonacci bar ──────────────────────────────────────────────
function FibTable({ state }: { state: DPState }) {
  const row = Array.isArray(state.dp[0]) ? state.dp[0] : state.dp as unknown as number[]
  return (
    <div className="overflow-x-auto">
      <table className="mx-auto border-collapse text-xs font-mono">
        <thead>
          <tr>
            {row.map((_, i) => (
              <th key={i} className="w-9 h-7 text-center text-gray-400 font-normal border border-gray-100">
                {i}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          <tr>
            {row.map((val, i) => {
              const cur = state.current as unknown as number | null
              const isCurrent = cur === i
              const isFilled  = val > 0 || (i === 0)
              return (
                <td key={i} className={`w-9 h-9 text-center border border-gray-200 font-medium transition-all duration-200 ${
                  isCurrent ? 'bg-amber-100 text-amber-800 ring-2 ring-amber-400'
                  : isFilled ? 'bg-green-50 text-green-800'
                  : 'text-gray-300'
                }`}>
                  {isFilled ? val : ''}
                </td>
              )
            })}
          </tr>
        </tbody>
      </table>
    </div>
  )
}

// ── 2-D LCS / Knapsack grid ───────────────────────────────────────
function Grid2D({ state, mode }: { state: DPState; mode: 'lcs' | 'knapsack' }) {
  const table = state.dp as number[][]
  const cur   = state.current as [number, number] | null
  const rows  = table.length
  const cols  = table[0]?.length ?? 0
  const colHeaders = mode === 'lcs'
    ? ['', '', ...(state.s2 ?? '').split('')]
    : Array.from({ length: cols }, (_, i) => String(i))

  return (
    <div className="overflow-auto max-h-64">
      <table className="border-collapse text-xs font-mono mx-auto">
        {mode === 'lcs' && (
          <thead>
            <tr>
              {colHeaders.map((c, i) => (
                <th key={i} className="w-8 h-6 text-center text-gray-400 font-normal border border-gray-100">
                  {c}
                </th>
              ))}
            </tr>
          </thead>
        )}
        <tbody>
          {table.map((row, r) => (
            <tr key={r}>
              {mode === 'lcs' && (
                <td className="w-8 h-8 text-center text-gray-400 border border-gray-100">
                  {r === 0 ? '' : (state.s1 ?? '')[r - 1]}
                </td>
              )}
              {row.map((val, c) => {
                const isCurrent = cur && cur[0] === r && cur[1] === c
                return (
                  <td key={c} className={`w-8 h-8 text-center border border-gray-200 transition-all duration-150 ${
                    isCurrent
                      ? 'bg-amber-100 text-amber-800 ring-2 ring-amber-400 font-bold'
                      : val > 0
                      ? 'bg-blue-50 text-blue-800'
                      : 'text-gray-300'
                  }`}>
                    {val || '0'}
                  </td>
                )
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export const DPTableVisualizer: React.FC<Props> = ({ state, mode }) => {
  if (!state?.dp) {
    return (
      <div className="flex items-center justify-center h-48 text-sm text-gray-400">
        DP Table — Phase 4
      </div>
    )
  }

  return (
    <div className="flex flex-col gap-3">
      {mode === 'fibonacci' && <FibTable state={state} />}
      {(mode === 'lcs' || mode === 'knapsack') && (
        <Grid2D state={state} mode={mode as 'lcs' | 'knapsack'} />
      )}
      <div className="flex gap-4 justify-center flex-wrap text-xs">
        {[
          ['bg-amber-100 ring-1 ring-amber-400', 'Current cell'],
          ['bg-blue-50',   'Computed'],
          ['bg-white border border-gray-200', 'Empty'],
        ].map(([cls, label]) => (
          <div key={label} className="flex items-center gap-1.5">
            <div className={`w-4 h-4 rounded-sm ${cls}`} />
            <span className="text-gray-400">{label}</span>
          </div>
        ))}
      </div>
    </div>
  )
}
