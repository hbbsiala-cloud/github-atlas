# Findings (things learned that should not be learned twice)

- 2026-12-23. The catalogue was built from top search results and missed well-known repos. 27 were added from three best-of lists. Check such lists again before trusting the catalogue to be complete.
- 2026-12-23. I had read only 73 of 548 repos before choosing. Read first, choose second.
- 2026-12-23. ECC moved from version c2b761e to 88e768f within hours. Always pin the version that was checked and run that same copy.
- 2026-12-23. ECC's scorecard runs with no network and only reads the target. Result for this project: 15 of 39 before, 22 of 39 after adding six role files, a security note and secret-file rules. The remaining points mostly ask for ECC itself to be installed, hooks, and GitHub templates.
- 2026-12-23. ECC's installer, even on its smallest profile, would copy 77 folders and files into the project, and its agents module alone brings 72 role files. That is too much for this project. Six role files were taken instead.
- 2026-12-23. ECC's role files fix the AI model to the most expensive one. That line was removed so the owner's own choice applies.
- 2026-12-23. The scan's serious alerts on ECC were all in its test files (planted examples for its own scanners).
- 2026-12-23. Seven design rule sets disagree with each other. The owner's taste decides, through three variants.
