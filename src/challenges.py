"""Weekly Coding #3 — Metro City Help Center."""

from __future__ import annotations
from collections import deque


class ActionStack:

    def __init__(self) -> None:
        self.items: list[str] = []

    def push(self, action: str) -> None:
        self.items.append(action)

    def pop(self) -> str | None:
        if self.is_empty():
            return None

        return self.items.pop()

    def peek(self) -> str | None:
        if self.is_empty():
            return None

        return self.items[-1]

    def is_empty(self) -> bool:
        return len(self.items) == 0


class RequestQueue:

    def __init__(self) -> None:
        self.items: deque[str] = deque()

    def enqueue(self, name: str) -> None:
        self.items.append(name)

    def dequeue(self) -> str | None:
        if self.is_empty():
            return None

        return self.items.popleft()

    def peek(self) -> str | None:
        if self.is_empty():
            return None

        return self.items[0]

    def is_empty(self) -> bool:
        return len(self.items) == 0


def is_note_balanced(note: str) -> bool:
    stack: list[str] = []

    bracket_pairs = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    for character in note:

        if character in "([{":
            stack.append(character)

        elif character in ")]}":

            if not stack:
                return False

            if stack[-1] != bracket_pairs[character]:
                return False

            stack.pop()

    return len(stack) == 0


def process_request_line(citizens: list[str]) -> list[str]:
    queue = RequestQueue()
    served_order: list[str] = []

    for citizen in citizens:
        queue.enqueue(citizen)

    while not queue.is_empty():
        next_citizen = queue.dequeue()

        if next_citizen is not None:
            served_order.append(next_citizen)

    return served_order


def undo_recent_actions(actions: list[str], undo_count: int) -> list[str]:
    stack = ActionStack()

    for action in actions:
        stack.push(action)

    total_undo = min(undo_count, len(actions))

    for _ in range(total_undo):
        stack.pop()

    return stack.items