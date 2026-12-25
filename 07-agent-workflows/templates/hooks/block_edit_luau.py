#!/usr/bin/env python3
"""PreToolUse hook for the Studio MCP execute_luau tool.

Allows Luau only on the Client or Server data model, so a test agent does not
change the saved place through the Edit data model. It does not inspect the
Luau, which can still write to live services such as data stores.
Exit code 2 blocks the call; stderr is shown to the agent.
"""
import json
import sys


def main():
    try:
        event = json.load(sys.stdin)
        model = str(event["tool_input"].get("datamodel_type", "")).strip().lower()
    except (ValueError, KeyError, TypeError, AttributeError):
        print("Blocked: could not read the hook input.", file=sys.stderr)
        return 2

    if model in ("client", "server"):
        return 0
    print(
        "Blocked: run Luau on the Client or Server data model during play, "
        "not on Edit.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
