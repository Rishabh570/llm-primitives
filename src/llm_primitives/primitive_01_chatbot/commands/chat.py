import argparse

from prompt_toolkit import prompt
from prompt_toolkit.formatted_text import HTML

from llm_primitives.client import LLMProvider


def run(args: argparse.Namespace, provider: LLMProvider) -> None:
    print(f"Starting chat (model={args.model})")
    messages = []
    output = ""

    while True:
        # 0. Append LLM response (if any)
        if len(output) > 0:
            messages.append(provider.format_llm_response(output))
            # reset the output so the same output does not get appended multiple times when user submits empty inputs
            output = ""

        # 1. Take user input
        try:
            user_input = prompt(
                "> ",
                placeholder=HTML(
                    f"<ansibrightblack>Write your message to {args.model}</ansibrightblack>"
                ),
            )
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            return

        # 2. Prepare the messages (append the previous conversation)
        formatted_user_message = provider.format_user_message(user_input)
        if len(formatted_user_message["content"]) > 0:
            messages.append(formatted_user_message)

            # 3. Submit to the chosen provider
            output = provider.submit(messages)
            print()


# def printMsgs(msgs: list[dict]) -> None:
#     for txt in msgs:
#         print(f"msg: {txt['content']}")
