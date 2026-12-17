# Package status and currency

Written for the corrected package. It states what is current, what still carries pre-expansion figures on purpose, and what was left out.

## Current against the corrected screenplay

- `04_screenplay/THE_GIRL_WHO_LEFT_feature.pdf` and `.fountain`: 65 scenes, 63 script pages plus a title page.
- `04_screenplay/scene_index.csv`: 65 rows, one per scene, with the derived duration, page range, cast and dialogue line IDs.
- `04_screenplay/scene_acts.csv`: the scene-to-act list the timing tool uses.
- `04_screenplay/timing/`: the runtime document, the per-scene timing output, the tool and the rates file. All four agree with the scene index.
- `04_screenplay/baseline/`: the approved Part 1 Fountain source, unmodified.
- `03_character_bible/`: the seven named characters are unchanged by the expansion, and their identity anchors, wardrobe codes and voice notes still describe the screenplay as written.
- `02_theme_tone/treatment.md`: the guardrails hold for the expanded script. Nothing in the expansion contradicts them.

## Pre-expansion figures kept on purpose

- `01_logline_synopsis/approved_spine.md` and `spine_review_approved.md` carry the line "Act structure | Approx. 100 minutes" and act labels ending at 74-100 minutes. That is the approved spine as the user signed it off, and it is included unedited. The derived act timings in `04_screenplay/timing/` supersede those numbers. They do not change the structure.

## Left out because it is out of date

- The Part 1 `04_screenplay/runtime_and_pagination.md` states 40 numbered pages and a 100-minute editorial plan. Both are superseded by the timing document.
- The Part 1 `16_validation/review_notes.md` repeats the untested 100-minute allocation.
- Three section README files whose entire content was "Status: scaffold. Not ready for generation." They described a state that no longer exists. This README and `README.md` replace them.

## Known gaps in the set

- The character bible covers the seven named characters. The expanded script adds unnamed speaking roles, one scene each: the rider, the port clerk, the boy with the handcart, the woman with the cup, the deckhand at Bracken, the man at the shelter. They have no identity anchors because they are not named characters, and a production pass will need either an appendix of reference stills for them or a decision to cast them as day players with no fixed identity.
- The approved structure document is not in this package. Its description of N025A still says Sera enters the cup in the transfer book, which the final page does not do: the cup is set in the carton by the customer and never recorded. If the structure is added to the package later, that line needs one correction.
