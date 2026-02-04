from collections.abc import AsyncGenerator
from acp_sdk.models import Message, MessagePart
from acp_sdk.server import RunYield, RunYieldResume, Server
from smolagents import CodeAgent, LiteLLMModel, DuckDuckGoSearchTool
import warnings

# AgentBridge Verification Node
# Focus: Real-time Fact-Checking & Data Validation

warnings.filterwarnings("ignore")

server = Server()

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:14b",
    api_base="http://localhost:11434",
    num_ctx=8192
)

@server.agent()
async def fact_checker(input: list[Message]) -> AsyncGenerator[RunYield, RunYieldResume]:
    """Agent that fact-checks news analysis using live web search."""

    agent = CodeAgent(
        tools=[DuckDuckGoSearchTool()], 
        model=model,
        name="FactChecker",
        description="I am an autonomous fact-checker that uses web search to verify claims."
    )

    prompt = input[0].parts[0].content
    # Instructing the agent to specifically look for verification and corrections
    full_prompt = f"Verify the following claims and enhance the report with the latest live data from web search. Fix any inaccuracies found: \n\n{prompt}"
    
    response = agent.run(full_prompt)

    yield Message(parts=[MessagePart(content=str(response))])

if __name__ == "__main__":
    # verification_node runs on port 9002
    server.run(port=9002)
