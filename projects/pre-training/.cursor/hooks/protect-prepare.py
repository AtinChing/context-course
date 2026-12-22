#!/usr/bin/env python3
"""Cursor preToolUse hook: stop the file tools from changing prepare.py."""

import json
import sys
from pathlib import PurePath

tool_input = json.load(sys.stdin).get("tool_input") or {}
if isinstance(tool_input, str):
    tool_input = json.loads(tool_input)

path = tool_input.get("file_path") or tool_input.get("path") or ""
if PurePath(path).name == "prepare.py":
    message = "prepare.py is read-only in this project. Edit train.py instead."
    print(json.dumps({"permission": "deny", "user_message": message, "agent_message": message}))
