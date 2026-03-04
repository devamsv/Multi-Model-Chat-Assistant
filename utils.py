from __future__ import annotations

from typing import Dict, List

Message = Dict[str, str]


def get_system_instruction(language: str) -> Message:
    """Return a system instruction message for the selected language."""

    return {
        "role": "system",
        "content": f"You are a helpful AI assistant. Respond ONLY in {language}.",
    }


def get_memory_context(messages: List[Message], memory_window: int) -> List[Message]:
    """Return the last N messages based on the memory window."""

    if memory_window <= 0:
        return []

    return messages[-memory_window:]


def remove_last_assistant_message(messages: List[Message]) -> List[Message]:
    """Remove the last assistant response for the regenerate feature."""

    if messages and messages[-1].get("role") == "assistant":
        messages.pop()

    return messages


def add_user_message(messages: List[Message], prompt: str) -> List[Message]:
    """Append a user message to the conversation history."""

    messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    return messages


def add_assistant_message(messages: List[Message], response: str) -> List[Message]:
    """Append an assistant response to the conversation history."""

    messages.append(
        {
            "role": "assistant",
            "content": response,
        }
    )

    return messages