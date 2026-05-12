from collections import deque

_memory = deque(maxlen=20)


def save_message(role: str, content: str):
    _memory.append({"role": role, "content": content})


def get_recent_messages():
    return list(_memory)