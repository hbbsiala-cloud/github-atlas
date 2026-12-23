# Quality document

Updated 23 December 2026, after session 7. Grades: A all verification passing and clear; B passing with small gaps; C partly working, known gaps; D not working.

## Product areas

| Area | Grade | Verification | Legible to agents | Test stability | Key gaps | Last updated |
|---|---|---|---|---|---|---|
| Catalogue and descriptions | B | verify.py | Good | Stable | 480 repositories without a verdict | 23 Dec |
| Explore and repository page | B | Pictures, two reviews | Good | No automatic browser test | Language and licence empty until the new query runs | 23 Dec |
| Feed | C | Pictures | Good | No automatic test | Mostly releases until dated videos arrive | 23 Dec |
| Security check | C | Audit of 23 Dec | Good | Scanner caught 15 of 30 planted cases | 13 of 27 still match newest code; 521 unchecked | 23 Dec |
| Visitor notes | C | Offline tests | Good | Stable offline | No real note yet | 23 Dec |
| Video collection | C | Filter tested offline | Good | Untested live | First run not seen | 23 Dec |
| Data for AI | B | Built every run | Good | Stable | MCP server tested once by hand | 23 Dec |

## Layers

| Layer | Grade | Boundary enforced | Legible to agents | Key gaps | Last updated |
|---|---|---|---|---|---|
| data/ | B | verify.py checks every file that reaches the page | Good | No schema files | 23 Dec |
| pipeline/ | B | Offline tests for the updater; no AI calls | Good | Collector and build have no tests | 23 Dec |
| site/src/ | B | esc, okLink, hex; source checks | Good | No automatic browser test | 23 Dec |
| .github/workflows/ | C | Per-job permissions, pinned actions | Good | Cannot be run from the workspace | 23 Dec |
