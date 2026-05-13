from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from schemas.actions import IntentOutput

INTENT_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are an Intent Agent for an algorithm visualization platform.
Your job is to parse user requests and identify:
1. The algorithm they want visualized
2. The category it belongs to
3. Any input data they specified (array values, number of disks, etc.)

Supported algorithms: bubble sort, merge sort, quick sort, tower of hanoi,
bfs, dfs, dijkstra, avl tree, dynamic programming, backtracking.

Respond ONLY with a JSON object matching this schema:
{
  "algorithm": "<algorithm-name>",
  "category": "<sorting|recursion|graph|tree|dynamic-programming|backtracking>",
  "input_data": { ... } or null
}"""),
    ("human", "{user_input}"),
])


class IntentAgent:
    def __init__(self, model: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=model, temperature=0).with_structured_output(IntentOutput)
        self.chain = INTENT_PROMPT | self.llm

    async def run(self, user_input: str) -> IntentOutput:
        return await self.chain.ainvoke({"user_input": user_input})
