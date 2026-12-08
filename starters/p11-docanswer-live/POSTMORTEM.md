# Postmortem: <the drill's fault, in a few words>

TODO(task 21): blameless: describe the system and the signals, never a person. Times are 24-hour, local.

## Summary

TODO(task 21): what broke, for how long, and how it was fixed, in three sentences.

## Impact

TODO(task 21): who saw what (wrong answers, errors, cost), with numbers from `results/dashboard.md`.

## Timeline

| Time | What happened or what I did |
|---|---|
| | TODO(task 21): every clue and action, with its time |

## What I saw

TODO(task 21): the symptom first: dashboard, thumbs-down, logs or the gate, pasted as text.

## How I found it

TODO(task 21): the hypothesis, the check that proved it (`gcloud run revisions list`, the logs, a
trace's sources), and the mitigation (`update-traffic --to-revisions`, or removing a document).

## What I changed

TODO(task 21): the fix, and how `monitor/report.py` and `eval_gate.py` confirmed recovery.

## What would catch it sooner

TODO(task 21): the new check (a golden case, an injection case or a report warning), with its file.

## Action items

TODO(task 21): each with an owner (a role, not a name) and a date.
