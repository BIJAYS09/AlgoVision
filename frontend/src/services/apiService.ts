// services/apiService.ts
// HTTP client for the FastAPI backend

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export interface VisualizeResponse {
  algorithm: string
  category: string
  pseudocode: string[]
  time_complexity: string
  space_complexity: string
  algo_explanation: string
  visualizer_type: string
  execution_states: Record<string, unknown>[]
  total_steps: number
  animation_instructions: Record<string, unknown>[]
}

export interface ExplainResponse {
  step: number
  action: string
  explanation: string
  key_insight?: string
}

export interface AlgorithmListResponse {
  algorithms: { id: string; name: string; category: string }[]
}

async function post<T>(path: string, body: unknown): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  if (!res.ok) {
    const err = await res.text()
    throw new Error(`API error ${res.status}: ${err}`)
  }
  return res.json() as Promise<T>
}

async function get<T>(path: string): Promise<T> {
  const res = await fetch(`${API_URL}${path}`)
  if (!res.ok) throw new Error(`API error ${res.status}`)
  return res.json() as Promise<T>
}

export const api = {
  visualize: (query: string, inputData?: Record<string, unknown>) =>
    post<VisualizeResponse>('/api/visualize', { query, input_data: inputData }),

  getStates: (algorithm: string, inputData?: Record<string, unknown>) =>
    post<{ algorithm: string; total_steps: number; states: Record<string, unknown>[] }>(
      '/api/states',
      { query: algorithm, input_data: inputData }
    ),

  explainStep: (params: {
    algorithm: string
    step: number
    action: string
    description: string
    stateContext: string
  }) =>
    post<ExplainResponse>('/api/explain', {
      algorithm: params.algorithm,
      step: params.step,
      action: params.action,
      description: params.description,
      state_context: params.stateContext,
    }),

  listAlgorithms: () => get<AlgorithmListResponse>('/api/algorithms'),
}
