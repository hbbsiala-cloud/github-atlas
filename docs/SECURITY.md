# Security rules for this project

- Never run, install or build code from a catalogued project. Read only, in a temporary folder.
- Skip files over 1 MB unless the owner allows more; say what was skipped.
- A light check is a scan plus reading what it flags. Report it as "passed a light check", never "safe".
- Record the full version id. A result applies to that version only.
- The checker of a finding should not be its finder: audit a sample of every batch.
- Known limits of our scanner (from the control test): it misses scrambled JavaScript, download-and-run lines in build files, logic backdoors and misspelled package names.
- Visitor notes are untrusted text: the page shows them as text only.
- No secrets in this repository. The updater needs only the token GitHub Actions provides by itself.

## Running an allowed program (owner's exception, 23 December 2026)

Only the four programs named in `AGENTS.md`. For each run:
1. Pin the exact version (full commit id) and do the light check on it first. In the files that will actually execute, read every place that runs a command, writes or deletes a file, or could use the network. If that is too much to read, do not run it.
2. Run on a copy of the project in a temporary folder, never in the real repository.
3. Run with an empty environment (no tokens, no git credentials), a temporary home folder, and no network unless the program cannot work without it. If it needs the network, say so before running and list the hosts.
4. Do not install its dependencies from the internet without reading what they are. Prefer programs that run with what is already installed.
5. Never let it install hooks or anything that would later execute on the owner's computer.
6. Save the command, the version and the output under `docs/evidence/`.
