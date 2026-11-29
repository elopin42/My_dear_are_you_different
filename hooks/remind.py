#!/usr/bin/env python3
"""UserPromptSubmit hook: keeps the mode alive across a long session.

It reads the session transcript, finds the last /neurodivergent:mode or
/neurodivergent:off command, and when the mode is on, adds a short reminder
to Claude's context with the active profiles and the path of the full skill.
This survives context compaction, which can summarize the skill text away.

It never blocks a prompt and never prints anything when the mode is off.
Any error makes it exit silently.
"""
import json
import os
import re
import sys

MODE = "<command-name>/neurodivergent:mode</command-name>"
OFF = "<command-name>/neurodivergent:off</command-name>"
ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
PROFILES = ("autism", "adhd", "dyslexia", "gifted")


def last_state(path):
    """Return (on, args) from the last mode or off command in the transcript."""
    state = (False, "")
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if MODE not in line and OFF not in line:
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if entry.get("type") != "user":
                continue
            content = entry.get("message", {}).get("content", "")
            if isinstance(content, list):
                content = "\n".join(
                    c.get("text", "") for c in content if isinstance(c, dict)
                )
            if not isinstance(content, str):
                continue
            i_mode, i_off = content.rfind(MODE), content.rfind(OFF)
            if i_off > i_mode:
                state = (False, "")
            elif i_mode >= 0:
                m = ARGS.search(content)
                state = (True, m.group(1).strip() if m else "")
    return state


def reminder(args, root):
    named = [p for p in PROFILES if re.search(r"\b%s\b" % p, args.lower())]
    skill = os.path.join(root, "skills", "mode", "SKILL.md") if root else "skills/mode/SKILL.md"
    if named:
        profiles = "Active profiles: " + ", ".join(named) + "."
    else:
        profiles = "Active profiles: all four, blended (base mode)."
    ban = (
        "The rule against the default concept applies, with its disruptive and "
        "out-of-the-box moves: break the assumption every standard answer shares, "
        "and name then remove the unstated limits of the request."
        if not named or {"adhd", "dyslexia"} & set(named)
        else "The rule against the default concept does not apply to this selection; "
        "still name the unstated limits the answer keeps and check the premise."
    )
    return (
        "Neurodivergent mode is active in this session, started with "
        "/neurodivergent:mode. " + profiles + " " + ban + " "
        "Closed questions get the direct answer. A concept chosen earlier in the "
        "session stays the ground for follow-up requests. The answer never mentions "
        "the mode. The full instructions are in " + skill + "; when they are no "
        "longer in context, they are read again before answering. If the user has "
        "asked in their own words to stop the mode, it is off and this note does "
        "not apply."
    )


def main():
    try:
        data = json.load(sys.stdin)
        path = data.get("transcript_path") or ""
        if not path or not os.path.isfile(path):
            return
        on, args = last_state(path)
        if not on:
            return
        root = os.environ.get("CLAUDE_PLUGIN_ROOT", "")
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": reminder(args, root),
            }
        }))
    except Exception:
        return


if __name__ == "__main__":
    main()
