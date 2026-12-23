# 5. Trust a repository by its permanent id

Date: 2026-12-23. Status: accepted.

## Context
A deleted or renamed repository's name can be registered again by someone else, who would inherit our verdict.

## Decision
The updater stores GitHub's node id the first time it sees a repository (`data/ids.json`). A different id under the same name is treated as not reachable.

## Consequences
The first sighting is trusted. Entries added before this date were pinned at the first run after it.
