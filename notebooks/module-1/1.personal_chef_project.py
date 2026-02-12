from dotenv import load_dotenv

load_dotenv()

from langchain.tools import tool
from typing import Dict, Any
from tavily import TavilyClient

tavily_client = TavilyClient()

@tool
def web_search(query: str) -> Dict[str, Any]:
    
    """Search the web for information"""
    
    return tavily_client.search(query)

from langchain.agents import create_agent
from langchain_groq import ChatGroq

system_prompt = "You are a recipe generation agent. Users will provide lists of ingredients or leftovers from their home. Respond with 1-3 simple, feasible recipes using only those items and the web search tool."

model_groq = ChatGroq(
    model="qwen/qwen3-32b",
)

agent = create_agent(
    model=model_groq,
    tools=[web_search],
    system_prompt=system_prompt,
)
