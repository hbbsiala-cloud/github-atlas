# Independent code, motion and security review of the new first screen (23 December 2026)

Reviewer: a separate reader working from ECC's `code-reviewer` role file. It did not write the code. It followed ponytail's review order, answered emilkowalski's ten standards, and went through security-audit-skill's phases. It ran no browser.

Verdict: approve with fixes. No critical or high finding. Motion: all ten standards pass, verdict Approve. Security: confirmed findings 0; one item "needs validation" (server headers are not in the repository).

| # | Level | Finding | Checked by me | Answer |
|---|---|---|---|---|
| 1 | Medium | Going Back lost the scroll position, the length of the list and the category filters | True | Back restores the scroll position; the list keeps its length; filters last until another category is opened. Tested |
| 2 | Medium | A double click could travel two steps | Plausible; not reproduced before fixing | Second click ignored in the sky. Tested |
| 3 | Medium | The centre's text was rewritten on every pointer move, with a possible loop | True for the repeated work | Rewritten only when the item under the pointer changes; never while on the centre |
| 4 | Medium | "Share your result below" pointed at a hidden form | True (my first search missed it; a second search found it) | Sentence removed |
| 5 | Medium | A long repository name could be cut off in the centre on hover | True by arithmetic | The centre shows the short name, two lines at most. Tested |
| 6 | Low | Switching "By job" and "By category" replayed the entrance | True | No motion when the picture is the same |
| 7 | Low | The centre's own animation played only once | True | Removed |
| 8 | Low | At home the arrival order mixed jobs and dots without meaning | True | Everything at home arrives together; elsewhere 30 ms steps for the first four |
| 9 | Low | Repository title split by a gap; labels pulled stars off their orbit | True | Title fixed; every item is now centred on its point with its name under it |
| 10 | Low | Weak tests (title on screen, phone views of category and repository, hover, double click, Back) | True | Seven checks added; 35 pass. `verify.py` now reads both style files |
| 11 | Low | Fixed text "three groups"; wrong message for an empty category | True | Both corrected |

Dead code named by the reviewer and removed: a duplicate address function in the page and in the build, an attribute used as a variable, an unused counter, a silent "follow" key. Left in place by the owner's "hidden, not removed": the feed, follow and notes code and an empty window element (about 25 lines that cannot run).

Hardening added: `verify.py` checks that every job's icon is a plain name that exists in the icon file.

Not checked by the reviewer: anything needing a browser (covered afterwards by `tests/browser_check.py`), screen-reader output, the Python scripts' runs, the built files.
