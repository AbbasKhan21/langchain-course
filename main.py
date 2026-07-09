from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

@tool
def search(query: str) -> str:
    """
    Search the web for information about the query.
    Args:
        query: The query to search for.
    Returns:
        The information about the query.
    """
    print(f"Searching for {query}")
    return "Tokyo weather is sunny"

llm = ChatOpenAI()
tools = [search]
agent = create_agent(
    model=llm,
    tools=tools,
)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": [HumanMessage(content="What is the weather in Tokyo?")]})
    print(result)


if __name__ == "__main__":
    main()
