// components/visualizers/BacktrackingGridVisualizer.tsx
// N-Queens backtracking grid visualizer
import React from 'react'

interface GridState {
  board: number[][]   // -1 = empty, 0 = queen, anything else = attacked
  n?: number
  row?: number | null
  col?: number | null
  action?: string
}

interface Props {
  state: GridState | null
}

const CELL_COLORS: Record<string, string> = {
  queen:     'bg-violet-500 text-white',
  try:       'bg-amber-100',
  conflict:  'bg-red-100',
  backtrack: 'bg-gray-100',
  empty:     '',
}

export const BacktrackingGridVisualizer: React.FC<Props> = ({ state }) => {
  if (!state?.board) {
    return (
      <div className="flex items-center justify-center h-48 text-sm text-gray-400">
        Backtracking Grid — Phase 4
      </div>
    )
  }

  const { board, row: curRow, col: curCol, action, n } = state
  const size = board.length

  return (
    <div className="flex flex-col items-center gap-3">
      <div
        className="grid border border-gray-200"
        style={{
          gridTemplateColumns: `repeat(${size}, minmax(0, 1fr))`,
          width: Math.min(size * 44, 352),
        }}
      >
        {board.map((rowArr, r) =>
          rowArr.map((cell, c) => {
            const isQueen   = cell === 0
            const isCurrent = r === curRow && c === curCol
            const isLight   = (r + c) % 2 === 0

            let cellClass = isLight ? 'bg-gray-50' : 'bg-white'
            if (isQueen)   cellClass = 'bg-violet-500'
            if (isCurrent && action === 'try')       cellClass = 'bg-amber-200'
            if (isCurrent && action === 'conflict')  cellClass = 'bg-red-200'
            if (isCurrent && action === 'backtrack') cellClass = 'bg-red-100'
            if (isCurrent && action === 'place')     cellClass = 'bg-violet-500'

            return (
              <div
                key={`${r}-${c}`}
                className={`flex items-center justify-center border border-gray-100 transition-colors duration-150 ${cellClass}`}
                style={{ width: 44, height: 44 }}
              >
                {isQueen && (
                  <span className="text-white text-xl select-none">♛</span>
                )}
              </div>
            )
          })
        )}
      </div>

      {/* Legend */}
      <div className="flex gap-4 justify-center flex-wrap text-xs">
        {[
          ['bg-violet-500', 'Queen placed'],
          ['bg-amber-200',  'Trying'],
          ['bg-red-200',    'Conflict'],
          ['bg-red-100',    'Backtrack'],
        ].map(([cls, label]) => (
          <div key={label} className="flex items-center gap-1.5">
            <div className={`w-3.5 h-3.5 rounded-sm ${cls}`} />
            <span className="text-gray-400">{label}</span>
          </div>
        ))}
      </div>
    </div>
  )
}
