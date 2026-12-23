# Evaluator rubric

Meant for a reviewer that did not do the work. On 23 December 2026 (session 7) the scores below were written by the builder from the independent reviewers' reports, so treat them as a summary, not as an independent verdict.

| Category | Question | Score (0-2) | Notes |
| --- | --- | --- | --- |
| Correctness | Does the behaviour match what the owner asked? | 1 | Persona-led rebuild done; owner has not yet seen it |
| Verification | Did the required checks run, with evidence? | 2 | 13 offline tests, 27 build checks, contrast script, pictures, two review rounds |
| Scope discipline | Did the session stay inside its scope? | 1 | Large session: pipeline, page and documents together |
| Reliability | Does it survive a rerun without repair? | 2 | `sh init.sh` from clean passes |
| Maintainability | Clear enough for the next session? | 2 | Source split, rules in `docs/DESIGN.md` and `docs/FRONTEND.md` |
| Handoff readiness | Can a fresh session continue from the repo alone? | 2 | `progress.md`, `feature_list.json`, `docs/harness/session-handoff.md` |

## Verdict
Revise: accept once the owner has looked and the first automatic run with the new GitHub query is confirmed.

## Required follow-up
- Missing evidence: a real approved note; the first YouTube collector run; a phone in the hand.
- Next review trigger: after the owner's feedback.
