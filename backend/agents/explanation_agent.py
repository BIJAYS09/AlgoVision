from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from schemas.actions import ExplanationOutput
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()

EXPLANATION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are an Explanation Agent for an algorithm visualization platform.
Your job is to explain what is happening at each step of algorithm execution
in a clear, educational way suitable for CS students.

For each step, provide:
1. A 2-3 sentence explanation of what is happening and why
2. A key insight (optional): the most important concept illustrated by this step

Be concise and educational. Avoid jargon unless necessary.
Respond ONLY with valid JSON matching:
{
  "step": <step_number>,
  "action": "<action_name>",
  "explanation": "<2-3 sentence explanation>",
  "key_insight": "<optional key concept>"
}"""),
    ("human", """Algorithm: {algorithm}
Step number: {step}
Action: {action}
Description: {description}
Current state: {state_context}

Explain this step."""),
])


class ExplanationAgent:
    def __init__(self, model: str = "llama-3.3-70b-versatile"):
        self.llm = ChatGroq(model=model, temperature=0.3).with_structured_output(ExplanationOutput)
        self.chain = EXPLANATION_PROMPT | self.llm

    async def run(self, algorithm: str, step: int, action: str,
                  description: str, state_context: str) -> ExplanationOutput:
        return await self.chain.ainvoke({
            "algorithm": algorithm,
            "step": step,
            "action": action,
            "description": description,
            "state_context": state_context,
        })
