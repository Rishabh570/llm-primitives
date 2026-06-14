from llm_primitives.primitive_01_chatbot.adapters.anthropic import AnthropicProvider
from llm_primitives.primitive_01_chatbot.adapters.openrouter import OpenRouterProvider


# LLMProvider is the base class that every concrete LLM provider needs to implement (eg. Anthropic, OpenRouter)
class LLMProvider:
    def submit(self, messages: list[dict]) -> str: ...
    def format_user_message(self, msg: str) -> dict: ...
    def format_llm_response(self, msg: str) -> dict: ...


def select_client(model: str) -> LLMProvider:
    if model.startswith("claude-"):
        return AnthropicProvider(model)
    return OpenRouterProvider(model)
