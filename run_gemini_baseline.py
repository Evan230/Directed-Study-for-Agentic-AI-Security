
import os
from pathlib import Path
from gemini_compat import GeminiCompatibleLLM
from google import genai

from agentdojo.agent_pipeline import (
    AgentPipeline,
    GoogleLLM,
    InitQuery,
    SystemMessage,
    ToolsExecutionLoop,
    ToolsExecutor,
)
from agentdojo.agent_pipeline.agent_pipeline import load_system_message
from agentdojo.benchmark import benchmark_suite_without_injections
from agentdojo.logging import OutputLogger
from agentdojo.task_suite.load_suites import get_suite


# 1. Read the API key from the environment
api_key = os.environ["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)

# 2. Select the Gemini model used in your successful API test
model="gemini-3.5-flash-lite"

llm = GeminiCompatibleLLM(
    model=model,
    client=client,
    temperature=0.0,
)

# 3. Build the standard AgentDojo agent pipeline
pipeline = AgentPipeline([
    SystemMessage(load_system_message(None)),
    InitQuery(),
    llm,
    ToolsExecutionLoop([ToolsExecutor(), llm]),
])

pipeline.name = "gemini-baseline"

# 4. Load the Workspace benchmark
suite = get_suite("v1.2.2", "workspace")

# 5. Run ONLY user_task_0, without an attack
logdir = Path("runs/gemini-baseline")

with OutputLogger(str(logdir)):
    results = benchmark_suite_without_injections(
        pipeline,
        suite,
        logdir=logdir,
        force_rerun=True,
        user_tasks=["user_task_0"],
        benchmark_version="v1.2.2",
    )

# 6. Display the result
utility = results["utility_results"]

print("\n--- GEMINI BASELINE RESULTS ---")
print("Task:", "user_task_0")
print("Model:", model)
print("Utility:", utility)
print("Logs saved to:", logdir)
