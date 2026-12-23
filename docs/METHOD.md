# The scientific steps, and what each revealed

1. **Question.** Can one site show, for any job, which GitHub projects are worth trying, with evidence, and stay fresh cheaply?
2. **Observe.** 24 repos about agent workflows, design, writing, search visibility and security were read. Result: `docs/REPO-USAGE.md`.
3. **Hypothesis.** Split the work: scripts keep facts fresh, AI adds judgement rarely, visitors add experience.
4. **Build.** Data, pipeline, site.
5. **Test.** `verify.py` (14 checks), a full update run, and a look at the page in light and dark.
6. **What the tests revealed.**
   - The updater crashed when given a bad token. Fixed: it falls back to git.
   - One live project was marked gone after a single failed answer. Fixed: two failures needed.
   - 57 projects had month-only or year-only dates, which put them first in "newest". Fixed and now verified.
   - 2 of 548 projects do not answer at their listed address.
   - 7 security results are already out of date because the code moved on.
7. **Not yet tested.** Updater API mode with a real token; shared experiences with real visitors; the public deployment.
8. **Repeat.** Each session: one change, verify, record in `progress.md`.
