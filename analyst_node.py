from collections.abc import AsyncGenerator
from acp_sdk.models import Message, MessagePart 
from acp_sdk.server import RunYield, RunYieldResume, Server
from crewai import Crew, Task, Agent, LLM

# AgentBridge Analyst Node
# Focus: Comprehensive News Analysis & Insight Generation

server = Server()

llm = LLM(
    model="ollama_chat/qwen2.5:14b", 
    base_url="http://localhost:11434", 
    max_tokens=8192
)

@server.agent()
async def news_analyst(input: list[Message]) -> AsyncGenerator[RunYield, RunYieldResume]:
    """Agent that performs a deep analysis on current news topics."""

    agent = Agent(
        role="Senior News Analyst",
        goal="Provide a structured, insightful analysis of the news topic: {topic}",
        backstory="You are an expert geopolitical and technology analyst. You specialize in connecting dots between global events and providing deep context that others miss.",
        llm=llm
    )
    
    topic = input[0].parts[0].content
    
    task = Task(
        description=f"Analyze the following news event/topic in depth: {topic}. Provide context, potential impacts, and a summary of key takeaways.",
        expected_output="A structured 3-paragraph analysis of the topic with specific insights.",
        agent=agent
    )
    
    crew = Crew(agents=[agent], tasks=[task])
    task_output = await crew.kickoff_async()
    yield Message(parts=[MessagePart(content=str(task_output))])

if __name__ == "__main__":
    # analyst_node runs on port 9001
    server.run(port=9001)
