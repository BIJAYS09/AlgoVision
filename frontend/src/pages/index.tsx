// pages/index.tsx — Full visualization page with all Phase 1-4 algorithms
import React, { useState, useEffect, useCallback } from 'react'
import { useAnimationEngine }          from '../hooks/useAnimationEngine'
import { useAgentPipeline }            from '../hooks/useAgentPipeline'
import { AnimationControlBar }         from '../components/controls/AnimationControls'
import { AlgorithmPanel }              from '../components/panels/AlgorithmPanel'
import { ExplanationPanel }            from '../components/panels/ExplanationPanel'
import { AgentPipelinePanel }          from '../components/panels/AgentPipelinePanel'
import { SortingVisualizer }           from '../components/sorting/SortingVisualizer'
import { GraphVisualizer }             from '../components/graphs/GraphVisualizer'
import { TowerOfHanoiVisualizer }      from '../components/visualizers/TowerOfHanoiVisualizer'
import { AVLTreeVisualizer }           from '../components/trees/AVLTreeVisualizer'
import { DPTableVisualizer }           from '../components/visualizers/DPTableVisualizer'
import { BacktrackingGridVisualizer }  from '../components/visualizers/BacktrackingGridVisualizer'
import { api } from '../services/apiService'

interface AlgoConfig {
  id: string; name: string; cat: string
  time: string; space: string; pseudo: string[]
}

const ALGORITHMS: AlgoConfig[] = [
  { id:'bubble-sort',    name:'Bubble Sort',    cat:'Sorting',
    time:'O(n²)',        space:'O(1)',
    pseudo:['for i = 0 to n-1:','  for j = 0 to n-i-2:','    if arr[j] > arr[j+1]:','      swap(arr[j], arr[j+1])'] },
  { id:'merge-sort',     name:'Merge Sort',     cat:'Sorting',
    time:'O(n log n)',   space:'O(n)',
    pseudo:['mergeSort(arr, l, r):','  if l >= r: return','  m = (l+r)/2','  mergeSort(arr,l,m)','  mergeSort(arr,m+1,r)','  merge(arr,l,m,r)'] },
  { id:'quick-sort',     name:'Quick Sort',     cat:'Sorting',
    time:'O(n log n)*',  space:'O(log n)',
    pseudo:['quickSort(arr, lo, hi):','  if lo >= hi: return','  p = partition(arr,lo,hi)','  quickSort(arr,lo,p-1)','  quickSort(arr,p+1,hi)'] },
  { id:'tower-of-hanoi', name:'Tower of Hanoi', cat:'Recursion',
    time:'O(2ⁿ)',        space:'O(n)',
    pseudo:['hanoi(n, from, to, aux):','  if n == 1: move from→to','  hanoi(n-1, from, aux, to)','  move disk from→to','  hanoi(n-1, aux, to, from)'] },
  { id:'bfs',            name:'BFS',            cat:'Graph',
    time:'O(V+E)',       space:'O(V)',
    pseudo:['bfs(graph, start):','  queue = [start]','  visited = {start}','  while queue:','    node = dequeue()','    for nbr in graph[node]:','      if not visited: enqueue(nbr)'] },
  { id:'dfs',            name:'DFS',            cat:'Graph',
    time:'O(V+E)',       space:'O(V)',
    pseudo:['dfs(graph, start):','  stack = [start]','  while stack:','    node = stack.pop()','    if not visited:','      mark visited','      push neighbors'] },
  { id:'dijkstra',       name:'Dijkstra',       cat:'Graph',
    time:'O((V+E)logV)', space:'O(V)',
    pseudo:['dist[src]=0, dist[v]=∞','pq = [(0, src)]','while pq:','  d,u = pop_min(pq)','  for v,w in adj[u]:','    if dist[u]+w < dist[v]:','      dist[v] = dist[u]+w'] },
  { id:'avl-tree',       name:'AVL Tree',       cat:'Tree',
    time:'O(log n)',     space:'O(n)',
    pseudo:['insert(node, val):','  BST insert','  update height','  bf = h(left) - h(right)','  if |bf| > 1: rotate'] },
  { id:'n-queens',       name:'N-Queens',       cat:'Backtracking',
    time:'O(n!)',        space:'O(n)',
    pseudo:['solve(row):','  for col in range(n):','    if safe(row, col):','      place queen','      solve(row+1)','      backtrack'] },
  { id:'lcs',            name:'LCS',            cat:'Dynamic Programming',
    time:'O(m×n)',       space:'O(m×n)',
    pseudo:['for i in 1..m:','  for j in 1..n:','    if s1[i-1]==s2[j-1]:','      dp[i][j]=dp[i-1][j-1]+1','    else:','      dp[i][j]=max(dp[i-1][j],dp[i][j-1])'] },
]

const CATEGORIES = ['Sorting','Recursion','Graph','Tree','Backtracking','Dynamic Programming']
const byId = Object.fromEntries(ALGORITHMS.map(a => [a.id, a]))

export default function Home() {
  const [algoId,      setAlgoId]      = useState('bubble-sort')
  const [states,      setStates]      = useState<Record<string,unknown>[]>([])
  const [explanation, setExplanation] = useState('')
  const [loadingEx,   setLoadingEx]   = useState(false)
  const [loadingPipe, setLoadingPipe] = useState(false)
  const [arrayInput,  setArrayInput]  = useState('8 3 5 1 9 2 7 4')
  const [numDisks,    setNumDisks]    = useState(3)
  const [nQueens,     setNQueens]     = useState(6)
  const [errorMsg,    setErrorMsg]    = useState('')

  const [animState, controls] = useAnimationEngine(states)
  const { statuses, simulatePipeline } = useAgentPipeline()
  const meta = byId[algoId]

  const runPipeline = useCallback(async (id: string) => {
    setLoadingPipe(true); setErrorMsg(''); setExplanation('')
    controls.restart(); simulatePipeline()
    const inp: Record<string,unknown> = {}
    if (['bubble-sort','merge-sort','quick-sort'].includes(id)) {
      const arr = arrayInput.split(/[\s,]+/).map(Number).filter(n=>!isNaN(n)&&n>0&&n<1000).slice(0,14)
      inp.array = arr.length >= 2 ? arr : [8,3,5,1,9,2,7,4]
    }
    if (id==='tower-of-hanoi') inp.disks = numDisks
    if (id==='n-queens') inp.n = nQueens
    try {
      const res = await api.getStates(id, inp)
      setStates(res.states ?? [])
    } catch {
      setErrorMsg('Backend offline — start the server and click Generate.')
      setStates([{ step:0, action:'initial',
        description:`Start the backend (python run.py) then click Generate to visualize ${byId[id]?.name ?? id}.` }])
    } finally { setLoadingPipe(false) }
  }, [arrayInput, numDisks, nQueens])

  useEffect(() => { runPipeline(algoId) }, [algoId])
  useEffect(() => { setExplanation('') },  [animState.step])

  const explainStep = async () => {
    const cur = animState.currentState; if (!cur) return
    setLoadingEx(true)
    try {
      const res = await api.explainStep({
        algorithm: algoId, step: animState.step,
        action: String(cur.action??''), description: String(cur.description??''),
        stateContext: JSON.stringify(cur).slice(0,600),
      })
      setExplanation(res.explanation ?? '')
    } catch { setExplanation('Start the backend server to get AI step explanations.') }
    setLoadingEx(false)
  }

  const isSorting = ['bubble-sort','merge-sort','quick-sort'].includes(algoId)
  const isGraph   = ['bfs','dfs','dijkstra'].includes(algoId)
  const cur       = animState.currentState

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="border-b border-gray-200 bg-white px-6 py-3.5">
        <div className="flex items-center justify-between max-w-7xl mx-auto">
          <div>
            <h1 className="text-base font-semibold text-gray-900">AI Algorithm Visualization Platform</h1>
            <p className="text-xs text-gray-400">LangGraph · 5 AI Agents · WebSocket streaming · 10+ algorithms</p>
          </div>
          <div className="flex items-center gap-2 text-xs text-gray-500">
            <span className={`w-2 h-2 rounded-full ${loadingPipe?'bg-amber-400 animate-pulse':'bg-green-400'}`}/>
            {loadingPipe?'Pipeline running...':'Ready'}
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-4">

        {/* Algorithm selector */}
        <div className="flex gap-5 mb-4 flex-wrap">
          {CATEGORIES.map(cat => {
            const algos = ALGORITHMS.filter(a=>a.cat===cat)
            if (!algos.length) return null
            return (
              <div key={cat}>
                <div className="text-xs text-gray-400 font-medium mb-2 tracking-wider">{cat.toUpperCase()}</div>
                <div className="flex gap-1.5 flex-wrap">
                  {algos.map(a=>(
                    <button key={a.id} onClick={()=>setAlgoId(a.id)}
                      className={`algo-btn${algoId===a.id?' active':''}`}>{a.name}</button>
                  ))}
                </div>
              </div>
            )
          })}
        </div>

        {/* Input row */}
        <div className="flex gap-2 mb-4 items-center flex-wrap">
          {isSorting&&<>
            <label className="text-sm text-gray-500">Array:</label>
            <input value={arrayInput} onChange={e=>setArrayInput(e.target.value)}
              className="flex-1 min-w-40 font-mono text-sm border border-gray-200 rounded-lg px-3 py-1.5 bg-white"
              placeholder="e.g. 5 3 8 1 9 2 7 4"/>
          </>}
          {algoId==='tower-of-hanoi'&&<>
            <label className="text-sm text-gray-500">Disks:</label>
            <input type="range" min={2} max={7} value={numDisks}
              onChange={e=>setNumDisks(+e.target.value)} className="w-28"/>
            <span className="text-sm font-medium text-gray-700 w-4">{numDisks}</span>
          </>}
          {algoId==='n-queens'&&<>
            <label className="text-sm text-gray-500">Board N:</label>
            <input type="range" min={4} max={8} value={nQueens}
              onChange={e=>setNQueens(+e.target.value)} className="w-28"/>
            <span className="text-sm font-medium text-gray-700 w-4">{nQueens}</span>
          </>}
          <button onClick={()=>runPipeline(algoId)}
            className="px-4 py-1.5 text-sm bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
            Generate ↗
          </button>
          {errorMsg&&<span className="text-xs text-amber-600">{errorMsg}</span>}
        </div>

        {/* Main layout */}
        <div className="grid grid-cols-[1fr_210px] gap-3 items-start">

          {/* Left */}
          <div className="flex flex-col gap-3">
            <div className="panel">
              <div className="min-h-[210px] flex items-center justify-center mb-3">
                {loadingPipe
                  ? <div className="text-sm text-gray-400 animate-pulse">Running agent pipeline...</div>
                  : <>
                    {isSorting          && <SortingVisualizer          state={cur as never} algorithm={algoId as never}/>}
                    {isGraph            && <GraphVisualizer             state={cur as never} algorithm={algoId as never}/>}
                    {algoId==='tower-of-hanoi' && <TowerOfHanoiVisualizer state={cur as never} numDisks={numDisks}/>}
                    {algoId==='avl-tree'       && <AVLTreeVisualizer       state={cur as never}/>}
                    {algoId==='n-queens'       && <BacktrackingGridVisualizer state={cur as never}/>}
                    {algoId==='lcs'            && <DPTableVisualizer        state={cur as never} mode="lcs"/>}
                  </>
                }
              </div>
              <AnimationControlBar state={animState} controls={controls}/>
            </div>

            <div className="panel">
              <div className="section-label">EXPLANATION</div>
              <ExplanationPanel
                stepDescription={String(cur?.description??'')}
                explanation={explanation}
                onExplain={explainStep}
                loading={loadingEx}/>
            </div>
          </div>

          {/* Right sidebar */}
          <div className="flex flex-col gap-3">
            {meta&&(
              <div className="panel">
                <div className="section-label">ALGORITHM</div>
                <AlgorithmPanel name={meta.name} category={meta.cat}
                  timeComplexity={meta.time} spaceComplexity={meta.space} pseudocode={meta.pseudo}/>
              </div>
            )}
            <div className="panel">
              <div className="section-label">AGENT PIPELINE</div>
              <AgentPipelinePanel statuses={statuses}/>
            </div>
            {isGraph&&cur&&(
              <div className="panel">
                <div className="section-label">GRAPH STATE</div>
                {algoId==='dijkstra'&&cur.dist&&(
                  <div className="flex flex-col gap-0">
                    {Object.entries(cur.dist as Record<string,unknown>).map(([n,d])=>(
                      <div key={n} className="flex justify-between text-xs py-1 border-b border-gray-100 last:border-0">
                        <span className="text-gray-500">{n}</span>
                        <span className="font-mono font-medium text-gray-800">{String(d)}</span>
                      </div>
                    ))}
                  </div>
                )}
                {(algoId==='bfs'||algoId==='dfs')&&(
                  <div>
                    <div className="text-xs text-gray-400 mb-1">{algoId==='bfs'?'QUEUE':'STACK'}</div>
                    <div className="font-mono text-xs bg-gray-50 rounded px-2 py-1 min-h-5 text-gray-700">
                      {((algoId==='bfs'?cur.queue:cur.stack) as string[]|undefined)?.join(' → ')||'empty'}
                    </div>
                    <div className="text-xs text-gray-400 mt-2 mb-1">VISITED</div>
                    <div className="flex flex-wrap gap-1">
                      {['A','B','C','D','E','F','G','H'].map(n=>(
                        <div key={n} className={`w-6 h-6 rounded text-xs flex items-center justify-center font-medium transition-colors ${
                          (cur.visited as string[]|undefined)?.includes(n)?'bg-green-500 text-white':'bg-gray-100 text-gray-400'}`}>{n}</div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}
