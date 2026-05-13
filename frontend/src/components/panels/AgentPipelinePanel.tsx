// components/panels/AgentPipelinePanel.tsx
import React from 'react'
import type { AgentStatus } from '../../hooks/useAgentPipeline'

interface Props {
  statuses: AgentStatus[]
}

const STATUS_STYLES: Record<AgentStatus['status'], string> = {
  idle:    'bg-gray-50 text-gray-400 border-gray-200',
  running: 'bg-blue-50 text-blue-700 border-blue-200',
  done:    'bg-green-50 text-green-700 border-green-200',
  error:   'bg-red-50 text-red-700 border-red-200',
}

const STATUS_ICON: Record<AgentStatus['status'], string> = {
  idle:    '○',
  running: '◌',
  done:    '✓',
  error:   '✗',
}

export const AgentPipelinePanel: React.FC<Props> = ({ statuses }) => (
  <div className="flex flex-col gap-1.5">
    {statuses.map((agent, i) => (
      <div
        key={agent.name}
        className={`flex items-center gap-2 px-2.5 py-1.5 rounded-lg border text-xs transition-all duration-300 ${STATUS_STYLES[agent.status]}`}
      >
        <span className="w-4 text-center font-mono">{i + 1}</span>
        <span className="flex-1">{agent.label}</span>
        <span className="font-mono text-xs">{STATUS_ICON[agent.status]}</span>
      </div>
    ))}
  </div>
)
