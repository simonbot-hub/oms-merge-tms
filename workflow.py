"""A minimal workflow with start, in-progress, and end nodes."""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Node:
    name: str
    run: Callable[[], None]


def start() -> None:
    print("开始")


def in_progress() -> None:
    print("开始中")


def end() -> None:
    print("结束")


def build_workflow() -> list[Node]:
    return [
        Node("开始", start),
        Node("开始中", in_progress),
        Node("结束", end),
    ]


def main() -> None:
    for node in build_workflow():
        node.run()


if __name__ == "__main__":
    main()
