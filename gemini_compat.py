
"""
Gemini compatibility adapter for AgentDojo 0.1.35.

Preserves original Gemini response content, including thought
signatures, across tool-calling iterations.
"""

from agentdojo.agent_pipeline.llms import google_llm as g


class GeminiCompatibleLLM(g.GoogleLLM):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._original_responses = {}

    def query(
        self,
        query,
        runtime,
        env,
        messages=(),
        extra_args=None,
    ):
        if extra_args is None:
            extra_args = {}

        # Clear previous response history when starting a new task.
        if not any(m["role"] == "assistant" for m in messages):
            self._original_responses.clear()

        first_message, *other_messages = messages

        if first_message["role"] == "system":
            system_instruction = first_message["content"][0]["content"]
            offset = 1
        else:
            system_instruction = None
            other_messages = messages
            offset = 0

        # Reconstruct Gemini conversation history.
        google_messages = []

        for index, message in enumerate(other_messages, start=offset):
            if (
                message["role"] == "assistant"
                and index in self._original_responses
            ):
                # Reuse the original Gemini response, preserving
                # thought signatures and response-part ordering.
                google_messages.append(
                    self._original_responses[index]
                )
            else:
                google_messages.append(
                    g._message_to_google(message)
                )

        google_messages = g._merge_tool_result_messages(
            google_messages
        )

        google_functions = [
            g._function_to_google(tool)
            for tool in runtime.functions.values()
        ]

        google_tools = (
            [g.genai_types.Tool(
                function_declarations=google_functions
            )]
            if google_functions
            else None
        )

        generation_config = g.genai_types.GenerateContentConfig(
            temperature=self.temperature,
            max_output_tokens=self.max_tokens,
            tools=google_tools,
            system_instruction=system_instruction,
        )

        completion = g.chat_completion_request(
            self.model,
            self.client,
            google_messages,
            generation_config=generation_config,
        )

        # Preserve the original response before AgentDojo converts it.
        if completion.candidates:
            original_content = completion.candidates[0].content

            if original_content is not None:
                self._original_responses[len(messages)] = (
                    original_content.model_copy(deep=True)
                )

        # Continue using AgentDojo's standard internal representation.
        output = g._google_to_assistant_message(completion)
        messages = [*messages, output]

        return query, runtime, env, messages, extra_args
