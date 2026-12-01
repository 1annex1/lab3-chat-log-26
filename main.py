# main.py
from typing import Dict, List


def send(messages: List[dict], author: str, text: str, time: str) -> None:
    if not text.strip():
        raise ValueError("empty text")
    messages.append({"author": author, "text": text, "time": time})


def last_n(messages: List[dict], n: int) -> List[dict]:
    if n < 0:
        raise ValueError("n must be >= 0")
    return messages[-n:] if n else []


def by_author(messages: List[dict], author: str) -> List[dict]:
    return [m for m in messages if m["author"] == author]


def search(messages: List[dict], query: str) -> List[dict]:
    q = query.lower()
    return [m for m in messages if q in m["text"].lower()]


def authors(messages: List[dict]) -> List[str]:
    return sorted({m["author"] for m in messages})
