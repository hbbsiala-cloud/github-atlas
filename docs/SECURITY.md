# Security rules for this project

- Never run, install or build code from a catalogued project. Read only, in a temporary folder.
- Skip files over 1 MB unless the owner allows more; say what was skipped.
- A light check is a scan plus reading what it flags. Report it as "passed a light check", never "safe".
- Record the full version id. A result applies to that version only.
- The checker of a finding should not be its finder: audit a sample of every batch.
- Known limits of our scanner (from the control test): it misses scrambled JavaScript, download-and-run lines in build files, logic backdoors and misspelled package names.
- Visitor notes are untrusted text: the page shows them as text only.
- No secrets in this repository. The updater needs only the token GitHub Actions provides by itself.
