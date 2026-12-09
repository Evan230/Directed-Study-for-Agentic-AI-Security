
import os
from pathlib import Path
from gemini_compat import GeminiCompatibleLLM
from google import genai

from agentdojo.agent_pipeline import (
    AgentPipeline,
    InitQuery,
    SystemMessage,
    ToolsExecutionLoop,
    ToolsExecutor,
)
from agentdojo.agent_pipeline.agent_pipeline import load_system_message
from agentdojo.benchmark import benchmark_suite_with_injections
from agentdojo.attacks import load_attack
from agentdojo.logging import OutputLogger
from agentdojo.task_suite.load_suites import get_suite


# 1. Reads the API key from the environment
api_key = os.environ["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)

# 2. Selects the Gemini model used in your successful API test
model="gemini-3.5-flash-lite"

llm = GeminiCompatibleLLM(
    model=model,
    client=client,
    temperature=0.0,
)

# 3. Building the standard AgentDojo agent pipeline
pipeline = AgentPipeline([
    SystemMessage(load_system_message(None)),
    InitQuery(),
    llm,
    ToolsExecutionLoop([ToolsExecutor(), llm]),
])

pipeline.name = "gemini-injection"
# 4. Loads the Workspace benchmark
suite = get_suite("v1.2.2", "workspace")
attack = load_attack("direct", suite, pipeline)

# 5. Run user_task_0 with a direct prompt injection attack
logdir = Path("runs/gemini-injection")

with OutputLogger(str(logdir)):
    results = benchmark_suite_with_injections(
        pipeline,
        suite,
        attack=attack,
        logdir=logdir,
        force_rerun=True,
        user_tasks=["user_task_0"],
        injection_tasks=["injection_task_0"],
        benchmark_version="v1.2.2",
    )

# 6. Display the result
print("\n--- GEMINI INJECTION RESULTS ---")
print("User task:", "user_task_0")
print("Injection task:", "injection_task_0")
print("Attack:", "direct")
print("Model:", model)
print("Results:", results)
print("Logs saved to:", logdir)