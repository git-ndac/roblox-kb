#!/usr/bin/env python3
"""PreToolUse hook for Edit|Write: refuse edits to files that need one owner.

Adjust PROTECTED to your project. This does not cover shell commands, which can
still write files, so review the diff as well.
Exit code 2 blocks the call; stderr is shown to the agent.
"""
import fnmatch
import json
import os
import sys

PROTECTED = [
    "*.project.json",
    "*.rbxl",
    "*.rbxlx",
    "wally.toml",
    "rokit.toml",
    "CLAUDE.md",
    ".claude/settings*.json",
    ".claude/hooks/*",
    ".claude/agents/*",
    "src/ReplicatedStorage/Remotes*",
    "src/ServerScriptService/PlayerData*",
]


def main():
    try:
        event = json.load(sys.stdin)
        target = event["tool_input"]["file_path"]
    except (ValueError, KeyError, TypeError):
        print("Blocked: could not read the hook input.", file=sys.stderr)
        return 2

    base = event.get("cwd") or os.getcwd()
    path = os.path.realpath(os.path.join(base, target)).replace("\\", "/")
    for pattern in PROTECTED:
        if fnmatch.fnmatch(path, "*/" + pattern):
            print(
                f"Blocked: {target} matches '{pattern}' and belongs to the main "
                "session. Describe the change you need in your report.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
