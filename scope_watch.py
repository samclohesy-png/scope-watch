#!/usr/bin/env python3
"""
scope_watch.py

Checks a meeting transcript against a baseline BRD and flags anything that
looks like scope drift: new/changed requirements, timeline changes, or
anything with commercial (contract/change-order) implications.

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    python scope_watch.py --brd path/to/brd.md --transcript path/to/transcript.txt

Optional:
    --slack-webhook https://hooks.slack.com/services/...
    (if omitted, the alert is printed to stdout instead of posted)
"""

import argparse
import json
import os
import sys
import time
import urllib.request

import anthropic

SYSTEM_PROMPT = """You are a delivery assistant that checks meeting transcripts \
against a baseline Business Requirements Document (BRD) to catch scope drift \
early. Scope drift means: a new or changed requirement, a timeline change, or \
anything with contractual/commercial implications (change orders, chargeable \
delays, etc).

Rules:
- Only flag things that are actually discussed in the transcript. Do not invent.
- For each flag, quote/reference what the BRD says, and what was said in the \
transcript, plainly.
- Rate each flag HIGH, MEDIUM, or LOW based on materiality (HIGH = contradicts \
explicit scope or commercial terms; MEDIUM = ambiguous or emerging risk; \
LOW = boundary was tested but held, informational only).
- If a scope boundary was raised but correctly reaffirmed as out of scope, \
include it as LOW/informational rather than omitting it — the log should show \
the boundary was tested.
- Keep the suggested action short and proportionate. This is a first-pass alert, \
not an escalation — don't recommend anything beyond "flag it" or "log it."
- Output ONLY valid JSON, no preamble, in this shape:

{
  "flags": [
    {
      "severity": "HIGH|MEDIUM|LOW",
      "title": "short label",
      "brd_reference": "what the BRD says",
      "transcript_reference": "what was said",
      "why_it_matters": "one or two sentences",
      "suggested_action": "one short sentence"
    }
  ]
}
"""


def run_scope_check(brd_text: str, transcript_text: str) -> dict:
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": (
                    f"BASELINE BRD:\n{brd_text}\n\n"
                    f"MEETING TRANSCRIPT:\n{transcript_text}\n\n"
                    "Run the scope check now."
                ),
            }
        ],
    )
    raw = "".join(block.text for block in message.content if block.type == "text")
    raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(raw)


def format_slack_message(result: dict, transcript_label: str) -> dict:
    flags = result.get("flags", [])
    severity_emoji = {"HIGH": "🔴", "MEDIUM": "🟠", "LOW": "🟡"}
    actionable = [f for f in flags if f["severity"] in ("HIGH", "MEDIUM")]

    lines = [f"*Scope Watch — {transcript_label}*"]

    # Lead with the call to action, not bury it at the end.
    if actionable:
        lines.append(f"Hey — this is worth investigating. {len(actionable)} of {len(flags)} flag(s) need action.\n")
    elif flags:
        lines.append(f"Nothing needs action, but {len(flags)} item(s) logged for the record.\n")
    else:
        lines.append("Nothing flagged this time.\n")

    for f in flags:
        emoji = severity_emoji.get(f["severity"], "⚪")
        lines.append(f"{emoji} *{f['title']}*")
        lines.append(f"   {f['why_it_matters']}")
        lines.append(f"   _Suggested: {f['suggested_action']}_\n")

    text = "\n".join(lines)
    return {"text": text}


def post_to_slack(webhook_url: str, payload: dict):
    req = urllib.request.Request(
        webhook_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    urllib.request.urlopen(req)


def step(label: str, pause: float):
    print(f"\n→ {label}")
    time.sleep(pause)


def main():
    parser = argparse.ArgumentParser(description="Check a transcript against a BRD for scope drift.")
    parser.add_argument("--brd", required=True, help="Path to baseline BRD (markdown or text)")
    parser.add_argument("--transcript", required=True, help="Path to meeting transcript")
    parser.add_argument("--slack-webhook", default=None, help="Slack incoming webhook URL (optional)")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Add short pauses and step labels between stages, for recording a walkthrough.",
    )
    args = parser.parse_args()

    pause = 1.2 if args.demo else 0.0

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Set ANTHROPIC_API_KEY in your environment before running this.")

    step(f"Reading BRD: {args.brd}", pause)
    brd_text = open(args.brd, encoding="utf-8").read()

    step(f"Reading transcript: {args.transcript}", pause)
    transcript_text = open(args.transcript, encoding="utf-8").read()

    step("Calling Claude to check transcript against BRD...", pause)
    result = run_scope_check(brd_text, transcript_text)
    flags = result.get("flags", [])
    print(f"  Done — {len(flags)} flag(s) returned.")
    time.sleep(pause)

    slack_payload = format_slack_message(result, os.path.basename(args.transcript))

    if args.slack_webhook:
        step("Posting alert to Slack...", pause)
        post_to_slack(args.slack_webhook, slack_payload)
        print("  Done — check your Slack channel.")
    else:
        step("Result:", 0)
        print(slack_payload["text"])


if __name__ == "__main__":
    main()
