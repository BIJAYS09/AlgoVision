from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from schemas.actions import AlgorithmOutput

ALGO_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are an Algorithm Reasoning Agent.
Given an algorithm name, produce:
- pseudocode (list of strings, one line per step)
- time complexity
- space complexity
- a short educational explanation (2-3 sentences)

Respond ONLY with valid JSON matching:
{
  "algorithm": "<name>",
  "pseudocode": ["line1", "line2", ...],
  "time_complexity": "O(...)",
  "space_complexity": "O(...)",
  "explanation": "..."
}"""),
    ("human", "Algorithm: {algorithm}"),
])


class AlgorithmAgent:
    def __init__(self, model: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=model, temperature=0).with_structured_output(AlgorithmOutput)
        self.chain = ALGO_PROMPT | self.llm

    async def run(self, algorithm: str) -> AlgorithmOutput:
        return await self.chain.ainvoke({"algorithm": algorithm})
