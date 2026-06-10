import argparse

from llm_primitives.client import select_client
from llm_primitives.primitive_01_chatbot.commands.chat import run as run_chat


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aichat",
        description="Primitive 01 - chatbot",
    )
    sub = parser.add_subparsers(dest="command", metavar="<command>")
    sub.required = True

    p_chat = sub.add_parser("chat", help="Start a chat session")
    p_chat.add_argument("--model", default="claude-sonnet-4-6", help="Model to use")
    p_chat.set_defaults(func=run_chat)

    # Add more commands support here

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    provider = select_client(args.model)
    args.func(args, provider)
