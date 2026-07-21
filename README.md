# scope-watch

Checks a meeting transcript against a baseline BRD and flags anything that
looks like scope drift — a new requirement, a timeline change, or anything
with contract/commercial implications — before it quietly becomes "assumed
scope."

This isn't a general summariser. It's deliberately narrow: BRD in, transcript
in, three kinds of thing flagged out. Everything else is ignored.

## Why

Scope drift rarely arrives as a formal change request. It arrives as "oh,
didn't we say we'd fold that in" halfway through an unrelated status call.
By the time it's noticed, it's often already been treated as agreed. This
catches it at the point it's said, not weeks later.

## What it flags

- **New or changed requirements** — anything discussed that isn't in the
  BRD's scope, or contradicts what's explicitly out of scope.
- **Timeline changes** — dates, windows, or milestones that shift from what's
  documented.
- **Commercial/contract implications** — anything that touches change orders,
  chargeable delays, or fixed terms in the BRD.

Each flag is rated HIGH / MEDIUM / LOW for materiality, references what the
BRD actually says vs what was said, and gets a short suggested action — this
is a first-pass alert, not an escalation engine.

## Usage

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...

python scope_watch.py --brd sample_data/project_atlas_brd.md \
                       --transcript sample_data/transcript_2026-07-14.txt
```

Add `--slack-webhook <url>` to post the alert straight to a channel instead
of printing it.

Add `--demo` to add short pauses and clear step labels between stages
(reading BRD → reading transcript → calling Claude → posting to Slack) —
useful when recording a walkthrough so it doesn't just flash past instantly.

## Sample data

`sample_data/` contains a fictional project ("Project Atlas") with a baseline
BRD and one meeting transcript, plus the actual output produced from a real
run of this check — see `scope_check_output_2026-07-14.md` and
`simulated_slack_alert.txt`.

## Notes

- Model used: `claude-sonnet-4-6`.
- The prompt is deliberately instructed not to invent flags — if nothing in
  the transcript touches the BRD, it should say so rather than manufacture
  a finding.
- This is a first cut. Natural next steps: running it across a rolling folder
  of transcripts, deduping repeat mentions of the same drift across meetings,
  and a lightweight change-log file it appends to over time.
