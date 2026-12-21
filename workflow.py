"""A minimal four-node workflow: 开始, 进行中1, 进行中2, 结束."""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Node:
    name: str
    run: Callable[[], None]


def start() -> None:
    print("开始")


def in_progress_1() -> None:
    print("进行中1")


def in_progress_2() -> None:
    print("进行中2")


def end() -> None:
    print("结束")


def build_workflow() -> list[Node]:
    return [
        Node("开始", start),
        Node("进行中1", in_progress_1),
        Node("进行中2", in_progress_2),
        Node("结束", end),
    ]


def main() -> None:
    for node in build_workflow():
        node.run()


if __name__ == "__main__":
    main()
