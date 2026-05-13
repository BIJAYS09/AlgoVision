// hooks/useAgentPipeline.ts
// Tracks which agent in the LangGraph pipeline is currently running
import { useState, useCallback } from 'react'

export type AgentName =
  | 'intent'
  | 'rag'
  | 'algorithm'
  | 'state_generator'
  | 'explanation'
  | 'visualization_mapper'
  | 'idle'
  | 'done'

export interface AgentStatus {
  name: AgentName
  label: string
  status: 'idle' | 'running' | 'done' | 'error'
}

const AGENTS: Omit<AgentStatus, 'status'>[] = [
  { name: 'intent',              label: 'Intent Agent'          },
  { name: 'rag',                 label: 'RAG Retrieval'         },
  { name: 'algorithm',           label: 'Algorithm Agent'       },
  { name: 'state_generator',     label: 'State Generator'       },
  { name: 'visualization_mapper',label: 'Visualization Mapper'  },
]

export function useAgentPipeline() {
  const [statuses, setStatuses] = useState<AgentStatus[]>(
    AGENTS.map(a => ({ ...a, status: 'idle' }))
  )
  const [running, setRunning] = useState(false)

  const simulatePipeline = useCallback(async () => {
    setRunning(true)
    setStatuses(AGENTS.map(a => ({ ...a, status: 'idle' })))

    for (let i = 0; i < AGENTS.length; i++) {
      setStatuses(prev =>
        prev.map((a, idx) => ({
          ...a,
          status: idx < i ? 'done' : idx === i ? 'running' : 'idle',
        }))
      )
      await new Promise(r => setTimeout(r, 300 + Math.random() * 200))
    }

    setStatuses(AGENTS.map(a => ({ ...a, status: 'done' })))
    setRunning(false)
  }, [])

  const reset = useCallback(() => {
    setStatuses(AGENTS.map(a => ({ ...a, status: 'idle' })))
    setRunning(false)
  }, [])

  return { statuses, running, simulatePipeline, reset }
}
