# 3. Approved notes disappear when edited

Date: 2026-12-23. Status: accepted.

## Context
An approved GitHub issue could be rewritten by its author after approval and would be republished every five minutes.

## Decision
A note counts only while its text and title are unchanged since the `approved` label was added, and only while the issue is open.

## Consequences
To re-approve an edited note, the owner removes and re-adds the label. The rule depends on GitHub's event times.
