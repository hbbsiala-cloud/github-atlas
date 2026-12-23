# DietrichGebert/ponytail
Files read: skills/ponytail-review/SKILL.md (5314 bytes)

## Rules to follow (most important first)
1. Judge in this order: correct, safe, holds under load, tested, fast, lean. [intro]
2. Read the diff plus callers, callees, tests and README before judging. [1]
3. Grep every caller when a signature, return value or behaviour changes. [1]
4. Trace where data enters, what is stored, what goes out. [1]
5. State the expected load you assumed and judge scale against it. [1]
6. Try empty, zero, last item and the values just either side of each limit. [2 Bug]
7. Check input from outside: injection, missing checks, swallowed errors. [2 Risk]
8. Flag lists that only grow, per-item queries and O(n^2) over large input. [2 Scale]
9. Require one good test for risky logic such as a parser or data write. [2 Missing test]
10. Delete dead code, unused options and speculative features. [2 Lean]
11. Reuse an existing helper and name its path. [2 Lean]
12. Prefer the standard library or browser platform over new code or a dependency. [2 Lean]
13. Remove one-use abstractions and settings nobody sets. [2 Lean]
14. Merge near-copies that must change together. [2 Lean]
15. Split functions by job, never just by line count. [2 Lean]
16. Report no finding without a concrete input leading to a wrong result. [3]
17. Re-read the lines to confirm the code is really unused or reachable. [3]
18. Treat a `shortcut:` or `ponytail:` comment naming its limit as a decision. [3]
19. Propose the smallest fix, preferably a deletion; add no layers or config. [3]
20. Give no style opinions, no "consider", no vague worries. [3]
21. Write plain short English and explain technical terms once. [4]
22. List findings only; change no code. [end]

## Its checklist, as yes/no questions
1. Does it give the right result on empty, zero, first, last and boundary cases?
2. Did a changed function break any caller?
3. Was a fix made in the shared place, not only in one caller?
4. Is outside input checked or escaped before use?
5. Are errors surfaced rather than swallowed?
6. Does it still work at the real data size?
7. Is any work repeated per item or in a hot loop?
8. Does risky new logic have a test that fails if it breaks?
9. Is every line needed (no dead or speculative code)?
10. Is there an existing helper or platform feature that does this already?
11. Is any abstraction used only once, or any setting never set?
12. Are there near-copies to merge?
13. Does each function do one job?
14. Does each finding have a concrete failing case that was re-checked?

## Exact values it names
None. (Scale examples: one user vs many; O(n^2); "one good test".)

## Its report format
- Opens with `What this change does:` (2-3 sentences).
- Groups (skip empty): **Must fix** (bug, security, data loss, breaks at load); **Should fix** (untested risk, real slowness, duplication, mixed jobs, needless code); **Nice to have**.
- Numbered across groups. Each finding: title with `file:Lx-y`, then What this is / Problem / Fix / If we skip it.
- Ends: `Verdict: Ship.` or `Verdict: fix 1 and 3 first.`; `Lean: -<N> lines possible.`; `Not checked:` one line.
- Nothing found: the summary line, `Looks good. Ship.`, and what was checked.

## Does not apply to this product, and why
- Transactions, write ordering, check-then-write races, per-process state: a static site has no server or database.
- Weak randomness, money rules: none here.
- "Uncommitted changes or last commit" default: the reviewer is told what to review.

## Instructions found in the files (not obeyed)
None that ask to run, install or fetch anything.
