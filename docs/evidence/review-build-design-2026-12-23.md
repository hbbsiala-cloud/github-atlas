# Independent design and accessibility review of the new first screen (23 December 2026)

Reviewer: a separate reader working from ECC's `a11y-architect` role file. It did not build the page. It read the source and ten screenshots and answered the checklists of agent-skills, impeccable, diagram-design, hallmark and logo-design-skill. It used no live browser and no screen reader.

Verdict: approve with fixes. No release blocker. impeccable score before the fixes: 27 of 40 ("Acceptable"); audit 11 of 16. Not scored again after the fixes.

| # | Level | Finding | Checked by me | Answer |
|---|---|---|---|---|
| F1 | Serious | Screenshots named "dark" showed the light page; the test report was older than the test | True. The test browser asked for light by default | Test now asks for dark unless a check says otherwise; pictures and report made again |
| F2 | Serious | The stop button sat inside the picture, where a screen reader may not announce it | True | Moved out; the test now fails if a button is inside |
| F3 | Serious | Selected buttons differed by colour only | True | Selected buttons now also carry a bar and bolder text |
| F4 | Serious | Single-key shortcuts could not be turned off | True | Switch added in the shortcuts window, remembered; tested |
| F5 | Should fix | Category dots at home: unnamed, tiny, overlapping tap areas; the label claimed the list held the same items | True | Dots cannot be tapped on touch screens or small skies; enlarged tap areas removed; label corrected |
| F6 | Should fix | Clipped and colliding text at 320 pixels | True | Labels and second line hidden under 360 pixels; button moved |
| F7 | Should fix | On phones the first screen was icons with no name | Partly: the title came after the sky | The place name now shows above the sky on phones. At home the title still follows the sky |
| F8 | Should fix | At 200% zoom the focused title could be off screen; the check only counted the element | True | On short narrow windows the sky is not shown; the check now measures the title's position |
| F9 | Should fix | The category sky added nothing: eight identical discs | True | Stars take the category's colour, differ clearly in size, carry a ring when people praised them, and the centre reads their description |
| F10 | Should fix | Nothing said the centre goes back | True | The centre shows a back arrow and the word Back |
| F11 | Should fix | Text of 11 pixels in three places | True | All 12 pixels |
| F12 | Should fix | The gold dot of the mark vanished on the light header | True (about 1.7 to 1) | Dot takes the text colour in the light theme |
| F13 | Should fix | The gold centre is a glare point in the dark theme | A judgement, plausible | Gold darkened about 15% in the dark theme. One token to change if the owner prefers the brighter gold |
| F14 | Should fix | At 1024 pixels wide the job names disappeared | True by arithmetic | Narrower list column and a lower threshold; tested at 1024 |
| F15 | Should fix | The focused title had no ring for keyboard users | True | Ring shown for keyboard users |
| F16 | Should fix | "Strongest" really means most starred when nobody reviewed; an activation tool for Windows appears among Developer tools | True | Wording changed to "reviewed ones first, then the most starred". The activation tool is a question for the owner |
| F17 | Polish | With JavaScript off: an empty gold disc and a bar covering the list | True | Sky not shown without JavaScript; the notice no longer covers the list |
| F18 | Polish | Dots between facts; slash with two meanings in the trail | True | Two dot separators replaced; trail uses a different mark. Some remain in the hidden feed |
| F19 | Polish | A reduced-motion rule that never ran | True | Deleted |
| F20 | Polish | A job's count (198) did not match its planets (121) | True | A job now counts its own main categories everywhere |
| F21 | Polish | "Map" and "sky" for one thing; info icon used twice | True | Button says "stars"; keyboard icon for shortcuts |
| F22 | Polish | Filter results not announced | True | Announced |
| F23 | Polish | Orbit line behind some labels; mark's gap off the 15-degree grid; two uses of 100vw in the old window code | True | Not done |

Could not be checked by the reviewer: any screen reader, forced colours, text-only zoom, 1920 width, hover states, an automatic accessibility scan, performance, likeness of the mark to existing logos.
