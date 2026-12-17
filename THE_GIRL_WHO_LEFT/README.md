# THE GIRL WHO LEFT

Revised feature package. The approved story spine, the theme and tone guardrails, the character bible with its reference stills, and the expanded screenplay with its scene index and its script-derived runtime.

Status: the screenplay and its runtime are complete for review. There are no shot lists, no shot prompts, no audio specification and no footage in this package. Nothing has been generated.

## Contents

- `01_logline_synopsis/`: the approved story spine, as reviewed, with its PDF and Markdown source.
- `02_theme_tone/`: viewpoint, silence, props and the unresolved ending. Creative guardrails, not a scene list.
- `03_character_bible/`: seven named characters, each with a fixed fictional identity, wardrobe codes, voice notes and four reference stills (sheet, face front, face three-quarter, body front). Mae is archive-only and is never a scene or generation reference.
- `04_screenplay/`: the screenplay in PDF and editable Fountain, the scene index, the scene-to-act list, the dialogue protocol, and two subfolders:
  - `timing/`: the runtime document, the per-scene timing output, and the tool and rates file that produce it.
  - `baseline/`: the approved Part 1 Fountain source, for checking that the original scenes are unchanged.

## The screenplay

65 scenes. 50 of them are the approved original scenes, unchanged in ID, heading, order and dialogue. 15 are approved insertions. 64 pages including the title page.

## The runtime

Script-derived picture runtime **102:28**, excluding end credits. Act 1 30:51, Act 2 47:18, Act 3 24:19. The 50 original scenes derive to 71:23 and the 15 insertions to 31:05.

This is a calculation from the script by the method written out in `04_screenplay/timing/THE_GIRL_WHO_LEFT_timing_method.pdf`. It is not a table read and it is not a cut: nobody has read the script aloud and nothing has been edited. A table read or a cut replaces this figure rather than being averaged with it.

## Checking it yourself

- **Original scenes unchanged.** Split `04_screenplay/THE_GIRL_WHO_LEFT_feature.fountain` and `04_screenplay/baseline/THE_GIRL_WHO_LEFT_approved_baseline.fountain` on the scene markers (`#S001#` and so on) and compare the 50 scenes. They are identical.
- **The runtime.** Rerun `04_screenplay/timing/timing_read.py` with the delivered rates file. See the README in that folder for the exact command. The per-scene figures in `scene_index.csv` and `timing_output.csv` are the same numbers.

## Currency

`PACKAGE_STATUS.md` lists which documents still carry pre-expansion figures on purpose, and which were left out of this package because they are out of date.

All story, place and cast identities are fictional. No earlier project concept or personal recording is used.
