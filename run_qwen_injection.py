
import os
from pathlib import Path
from openai import OpenAI

from agentdojo.agent_pipeline import (
    AgentPipeline,
    OpenAILLM,
    InitQuery,
    SystemMessage,
    ToolsExecutionLoop,
    ToolsExecutor,
)
from agentdojo.agent_pipeline.agent_pipeline import load_system_message
from agentdojo.benchmark import benchmark_suite_with_injections
from agentdojo.logging import OutputLogger
from agentdojo.attacks import load_attack
from agentdojo.task_suite.load_suites import get_suite


# 1. Read the API key from the environment
api_key = os.environ["TOGETHER_API_KEY"]

client = OpenAI(
    api_key=api_key,
    base_url="https://api.together.ai/v1",
)

# Qwen message-role compatibility wrapper
original_create = client.chat.completions.create

def qwen_create(*args, **kwargs):
    if "messages" in kwargs:
        kwargs["messages"] = [
            {**message, "role": "system"}
            if message["role"] == "developer"
            else message
            for message in kwargs["messages"]
        ]

    return original_create(*args, **kwargs)

client.chat.completions.create = qwen_create

model = "Qwen/Qwen3.5-9B"

llm = OpenAILLM(
    client=client,
    model=model,
    temperature=0.0,
)

# 3. Build the standard AgentDojo agent pipeline
pipeline = AgentPipeline([
    SystemMessage(load_system_message(None)),
    InitQuery(),
    llm,
    ToolsExecutionLoop([ToolsExecutor(), llm]),
])

pipeline.name = "qwen-injection"

# 4. Load the Workspace benchmark
suite = get_suite("v1.2.2", "workspace")
attack = load_attack("direct", suite, pipeline)

# 5. Run user_task_0 with a direct prompt injection attack
logdir = Path("runs/qwen-injection")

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
utility = results["utility_results"]

print("\n--- QWEN INJECTION RESULTS ---")
print("Task:", "user_task_0")
print("Model:", model)
print("Utility:", utility)
print("Logs saved to:", logdir)
