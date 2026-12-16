# AI Use Disclosure



## Project



Agentic AI Security and Governance: A Comparative Test Bench



\## AI-Assisted Development


OpenAI's ChatGPT and Google's Gemini were used as a development and research assistants throughout this project.



AI assistance included:



- Understanding AgentDojo's architecture, documentation, and benchmark execution process.

- Configuring the Python development environment and project dependencies.

- Troubleshooting model integration and API compatibility issues.

- Developing the Gemini compatibility adapter.

- Developing scripts for dataset preparation and analysis.

- Designing and implementing the custom preventive task, environment, tools, and evaluation criteria.

- Interpreting benchmark results and troubleshooting framework validation issues.

- Assisting with repository documentation and research progress updates.



AI-generated suggestions and code were implemented and tested locally by the student. Successful experimental results were obtained through actual benchmark execution rather than generated or hypothetical results.



## Gemini Compatibility Adapter



ChatGPT assisted in diagnosing a compatibility issue between AgentDojo 0.1.35 and Google's Gemini API involving the preservation of thought signatures during multi-turn tool interactions.



The resulting adapter, `gemini\_compat.py`, preserves the original Gemini response content when reconstructing conversation history for subsequent API requests.



The adapter is intended to address API compatibility rather than modify model behavior, governance controls, or benchmark evaluation criteria. It retains AgentDojo's existing tool execution and scoring mechanisms.



The adapter has been tested successfully in the Workspace baseline, Workspace injection, and custom preventive baseline experiments.


## Qwen Compatability Wrapper

ChatGPT assisted in diagnosing an API message-role compatibility error and developing a lightweight wrapper that translates the `developer` message role into the `system` role. The wrapper was tested successfully through the standard AgentDojo Workspace baseline.


## AI Models and Providers Under Evaluation



| Provider | Model | Access Method | Status |

|---|---|---|---|

| Google | gemini-3.5-flash-lite | Google Gemini API | Integrated and tested |

| Alibaba | Qwen3.5 9B | Hosting provider: Together AI | Integrated |


ChatGPT is used for development assistance and is not currently a model under experimental evaluation.



## Experimental Integrity



- Benchmark outcomes are obtained from actual model executions.

- Successful and unsuccessful experiments are distinguished from planned experiments.

- Compatibility modifications and known technical limitations are documented.

- Existing benchmark scoring mechanisms are retained.

- API credentials are stored outside the source code.

- Experimental logs are retained as supporting evidence.



## Known Limitations



The custom preventive suite currently encounters an unresolved injectability validation issue. AI assistance was used to investigate the issue, but an attempted compatibility modification did not resolve it and was excluded from the committed implementation.



This disclosure will be updated as additional models, experiments, and AI-assisted development activities are introduced.



Last updated: December 9, 2026.

