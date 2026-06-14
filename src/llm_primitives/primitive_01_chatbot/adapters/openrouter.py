from os import getenv

from openai import OpenAI


class OpenRouterProvider:
    def __init__(self, model: str) -> None:
        self.model = model
        self._client = OpenAI(
            base_url=getenv("OPENROUTER_BASE_URL"),
            api_key=getenv("OPENROUTER_API_KEY"),
        )

    def submit(self, messages: list[dict]) -> str:
        output = ""
        output = self._client.chat.completions.create(
            model=self.model,
            # extra_headers={
            #     "HTTP-Referer": "<YOUR_SITE_URL>",  # Optional. Site URL for rankings on openrouter.ai.
            #     "X-OpenRouter-Title": "<YOUR_SITE_NAME>",  # Optional. Site title for rankings on openrouter.ai.
            # },
            # pass extra_body to access OpenRouter-only arguments.
            # extra_body={
            # "models": [
            #   "openai/gpt-4o",
            #   "mistralai/mixtral-8x22b-instruct"
            # ]
            # },
            messages=messages,
        )

        print(output.choices[0].message.content)
        return ""

    def format_user_message(self, msg: str) -> dict:
        return {"role": "user", "content": msg}

    def format_llm_response(self, msg: str) -> dict:
        return {"role": "assistant", "content": msg}
