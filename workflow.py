"""A minimal workflow with a start node and an end node."""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Node:
    name: str
    run: Callable[[], None]


def start() -> None:
    print("start")


def end() -> None:
    print("end")


def build_workflow() -> list[Node]:
    return [
        Node("start", start),
        Node("end", end),
    ]


def main() -> None:
    for node in build_workflow():
        node.run()


if __name__ == "__main__":
    main()
