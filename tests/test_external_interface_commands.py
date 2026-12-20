#!/usr/bin/env python3
"""Regression tests for external interface command validation."""

import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from test_external_interfaces import _validate_route


class ExternalInterfaceCommandTest(unittest.TestCase):
    def test_command_resolution(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("writer", "reader"):
                executable = root / name
                executable.write_text("#!/bin/sh\n", encoding="utf-8")
                executable.chmod(0o755)
            route = {
                "type": "jira",
                "command": "writer",
                "read_command": "reader",
                "title_argument": "title",
                "due_date_argument": "due",
                "project": "TEST",
            }
            output = io.StringIO()
            with patch.dict(os.environ, {"PATH": directory}), contextlib.redirect_stdout(output):
                self.assertEqual(0, _validate_route({}, "Example", route))
                (root / "reader").chmod(0o644)
                self.assertEqual(1, _validate_route({}, "Example", route))
                self.assertIn("read_command", output.getvalue())

                route["command"] = "missing_writer"
                route["read_command"] = "missing_reader"
                output.seek(0)
                output.truncate()
                self.assertEqual(2, _validate_route({}, "Example", route))
                self.assertIn("missing_writer", output.getvalue())
                self.assertIn("missing_reader", output.getvalue())

    def test_explicit_executable_path(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            executable = Path(directory) / "command"
            executable.write_text("#!/bin/sh\n", encoding="utf-8")
            executable.chmod(0o755)
            route = {
                "type": "jira",
                "command": str(executable),
                "read_command": str(executable),
                "title_argument": "title",
                "due_date_argument": "due",
                "project": "TEST",
            }
            self.assertEqual(0, _validate_route({}, "Example", route))


if __name__ == "__main__":
    unittest.main()
