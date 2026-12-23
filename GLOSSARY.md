# GitHub Atlas

A catalogue of GitHub repositories with the evidence beside each one. These words appear on the site and in the data; use them exactly.

## Language

**Repository**:
One GitHub project in the catalogue, written `owner/name`.
_Avoid_: Project (in visitor-facing text), repo, tool

**Owner**:
The GitHub account that publishes a **Repository**.
_Avoid_: Maker, author

**Verdict**:
What people who tried a **Repository** say, as one label with sources: Top, Promising, Too early, Caution.
_Avoid_: Rating, score, review

**Light check**:
An automatic scan of one **Version** for warning signs, after which a reviewer reads what was flagged. Code is never run.
_Avoid_: Audit, security review, scan

**Passed light check**:
Nothing harmful was found in what was read during a **Light check**. Not proof of safety.
_Avoid_: Safe, secure, verified, clean

**On hold**:
An important part could not be read during a **Light check**. Treat as not checked.
_Avoid_: Failed, pending

**Code changed since**:
The **Repository** has newer code than the **Version** that passed.
_Avoid_: Outdated, stale

**Version**:
The full 40-character commit id that a **Light check** read.
_Avoid_: Release (that is a different thing), build

**Live facts**:
What a script reads from GitHub without judgement: stars, forks, language, licence, last push, latest release, reachable or not.
_Avoid_: Stats, metadata

**Pick**:
A **Repository** chosen by hand for the Picks tab.
_Avoid_: Featured, recommended

**Use case**:
A visitor's kind of work; it maps to categories in `data/jobs.json`.
_Avoid_: Persona, job (in visitor-facing text)

**Experience**:
A visitor's own short note on a **Repository**. On the public site it appears only after the site owner approves it.
_Avoid_: Review, comment, testimonial

**Auto-found**:
A video the daily YouTube search added and nobody here has watched. Shown with that warning and kept out of everything handed to AI.
_Avoid_: Suggested, related

## Relationships
A **Repository** has at most one **Verdict** and at most one **Light check**, each dated. **Live facts** change every few minutes; verdicts and checks change only when a person or an AI does the judgement work in `skills/`.

## Flagged ambiguities
- `data/projects.json` and the code say "project"; visitors read "repository". Same thing.
- "Release" means a GitHub release. "Version" means the commit a light check read.
