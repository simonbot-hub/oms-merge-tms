"""Tests for the four-node workflow."""

import contextlib
import io
import unittest

import workflow


class WorkflowTests(unittest.TestCase):
    def test_nodes_run_in_order(self) -> None:
        nodes = workflow.build_workflow()

        self.assertEqual(
            [node.name for node in nodes],
            ["开始", "进行中1", "进行中2", "结束"],
        )

    def test_main_prints_each_node_name_in_order(self) -> None:
        output = io.StringIO()

        with contextlib.redirect_stdout(output):
            workflow.main()

        self.assertEqual(output.getvalue().splitlines(), ["开始", "进行中1", "进行中2", "结束"])


if __name__ == "__main__":
    unittest.main()
