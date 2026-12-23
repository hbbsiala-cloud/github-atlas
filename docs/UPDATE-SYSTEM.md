# How the site stays fresh

## Three clocks
| What | How | How often | Cost |
|---|---|---|---|
| Live facts: reachable, newest version, stars, licence, last push | `pipeline/update.py` | Every 5 minutes on GitHub Actions (GitHub's floor; runs can start late) | No AI. Free on a public repository |
| One project, right now | "Check now" button on the public site | The moment a visitor presses it | None |
| Judgement: descriptions, verdicts, security | `skills/` with an AI or a person | Weekly, or when a project changes | AI usage |

## Why not every minute
GitHub's scheduler runs at most every 5 minutes and is often late, and one full run without a token takes about 2.5 minutes. With GitHub's token one run takes seconds, so the schedule is set to every 5 minutes, which is GitHub's floor. The "Check now" button covers the gap for the one project a visitor cares about.

## Put it online (owner's steps)
1. Create a public GitHub repository and upload this folder.
2. In the repository settings, turn on Pages with "GitHub Actions" as the source.
3. The workflow in `.github/workflows/update.yml` then updates, builds, verifies and publishes on its schedule.
4. Check the first run under the Actions tab. If `verify.py` fails, nothing is published.

## The Claude page
The page on Claude reads fresh live facts from its shared store (`meta/live`). Writing there needs an AI session, so it is updated on request or by a scheduled task (hourly at most, and each run uses AI usage).
