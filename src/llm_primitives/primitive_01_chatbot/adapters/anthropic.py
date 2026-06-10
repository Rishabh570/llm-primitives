import anthropic


class AnthropicProvider:
    def __init__(self, model: str) -> None:
        self.model = model
        self._client = anthropic.Anthropic()

    def submit(self, messages: list[dict]) -> str:
        # print("submitting prompt to Anthropic API")
        reply = ""

        with self._client.messages.stream(
            max_tokens=1024,
            messages=messages,
            model=self.model,
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)
                reply += text

        return reply

    def format_user_message(self, msg: str) -> dict:
        return {"role": "user", "content": msg}

    def format_llm_response(self, msg: str) -> dict:
        return {"role": "assistant", "content": msg}
