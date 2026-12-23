# Decisions and why

1. **Static site, one file, no framework.** 548 projects is small data. A framework would add weight, build steps and things to break, with no gain for visitors. Revisit above about 5,000 projects (then split data into files and load by category).
2. **Python standard library only for the pipeline.** Runs anywhere, nothing to install, easy for any agent to read.
3. **Updates by script, judgement by AI.** A script can ask GitHub every few minutes for almost nothing. AI work (verdicts, security) costs tokens, so it runs rarely and is dated. This is what makes frequent updates affordable.
4. **Evidence, not a single score.** Visitors see popularity, verdict with sources, and security status side by side and decide. A blended score would hide which part is weak.
5. **Honest security wording.** Our scanner caught 15 of 30 planted cases, so "passed" is always shown with "light check" and never as "safe".
6. **A project is called gone only after two failed checks in a row.** One failure was a network hiccup in testing.
7. **Experiences are short, unverified and labelled so.** One note per person per project; the owner can remove notes.
8. **Ideas from other repos are re-implemented, not pasted.** Layouts and formats are adapted under their licences, with credit in `docs/REPO-USAGE.md`.
9. **Nothing from a catalogued project is ever run.**


From 23 December 2026, each new decision is its own file in `docs/adr/`.
