# THE GIRL WHO LEFT

A feature film package: the approved story spine, the theme and tone guardrails, the character bible with reference stills, the finished screenplay with its scene index and its script-derived runtime, and the production breakdown that turns the script into a shot list.

The screenplay is original work by Abderrahmane Hoummad. All story, place and cast identities in it are fictional. No earlier project concept or personal recording is used.

Everything is in [`THE_GIRL_WHO_LEFT/`](THE_GIRL_WHO_LEFT/). Start with its README.

## What is in the package

- `THE_GIRL_WHO_LEFT/01_logline_synopsis/`: the approved story spine, with its PDF and Markdown source.
- `THE_GIRL_WHO_LEFT/02_theme_tone/`: viewpoint, silence, props and the unresolved ending.
- `THE_GIRL_WHO_LEFT/03_character_bible/`: seven named characters, each with a fixed fictional identity, wardrobe codes, voice notes and four reference stills. Mae is archive-only and never a scene or generation reference.
- `THE_GIRL_WHO_LEFT/04_screenplay/`: the screenplay in PDF and editable Fountain, the scene index, the scene-to-act list, the dialogue protocol, and two subfolders: `timing/` for the runtime document, the per-scene output and the tool that produces it, and `baseline/` for the approved source the original scenes can be checked against.
- `THE_GIRL_WHO_LEFT/05_production/`: the shot list, the continuity bible and the production tracker, with a plan that explains how the shot count was calculated.

## The screenplay

65 scenes. 50 are the approved original scenes, unchanged in ID, heading, order and dialogue. 15 are approved insertions. 64 pages including the title page.

## The runtime

Script-derived picture runtime **102:28**, excluding end credits. Act 1 30:51, Act 2 47:18, Act 3 24:19.

This is a calculation from the script, not a table read and not a cut. A table read or a cut replaces the figure rather than being averaged with it. The method, the rates and their sources are written out in `THE_GIRL_WHO_LEFT/04_screenplay/timing/THE_GIRL_WHO_LEFT_timing_method.pdf`.

## The production breakdown

**1,051 shots** across the 65 scenes, an average shot length of **5.9 seconds**, matching the 102:28 runtime scene by scene. Act 1 is 322 shots, Act 2 is 484, Act 3 is 245.

The count is calculated from the screenplay, not assumed. Every dialogue line is a shot of its own; action paragraphs split at sentence breaks; the pieces are packed into shots of 3.0 to 8.4 seconds, which is the length one generation can hold. All 306 dialogue line IDs in the scene index are placed, and no scene is changed.

- `THE_GIRL_WHO_LEFT/05_production/shot_breakdown.md`: the shot list written to be read, scene by scene. Framing, lens, movement, duration, what happens, the line, the sound and a generation prompt for every shot.
- `THE_GIRL_WHO_LEFT/05_production/shot_breakdown.csv`: the same 1,051 shots as data, one row each, for a script or a database.
- `THE_GIRL_WHO_LEFT/05_production/continuity_bible.md`: fixed appearance and wardrobe for every character, the sixteen locations with their geography and light, twenty props with their condition over time, and the screen direction rules that keep a room from flipping.
- `THE_GIRL_WHO_LEFT/05_production/production_tracker.csv`: every shot as a tracking row, from not started through finalised, with character continuity, location continuity, dialogue, audio, edit and QC fields.
- `THE_GIRL_WHO_LEFT/05_production/production_tracker.json`: the same tracker as JSON.
- `THE_GIRL_WHO_LEFT/05_production/failure_register.md`: the failure register. Every physical beat gets one honest attempt, the result is recorded, and only the beats the generator actually fails receive an alternative treatment.
- `THE_GIRL_WHO_LEFT/05_production/generation_schedule.md`: the shooting order for the short: which beats are generated as moving footage and which are carried as stills, the model and takes for each, and the evening-by-evening plan across the shoot on free capacity only, revised to Flow-only after the terms check on every route.
- `THE_GIRL_WHO_LEFT/05_production/PRODUCTION_PLAN.md`: how the shot count was derived, the average shot length and why, the arithmetic on generations, the 65-scene table, and the eight places where the screenplay resists being cut into shots.

No footage has been generated. Nothing in this package has been through a paid generation service.

## Running the timing tool

From `THE_GIRL_WHO_LEFT/04_screenplay/timing/`:

    python3 timing_read.py \
      --fountain ../THE_GIRL_WHO_LEFT_feature.fountain \
      --rates timing_rates.json \
      --acts ../scene_acts.csv \
      --out timing_output.csv

It needs Python 3 and nothing else. Every rate lives in `timing_rates.json`, so the calculation can be inspected and changed. The same source and the same rates always give the same numbers.

## Checking that the original scenes are unchanged

Split `THE_GIRL_WHO_LEFT/04_screenplay/THE_GIRL_WHO_LEFT_feature.fountain` and `THE_GIRL_WHO_LEFT/04_screenplay/baseline/THE_GIRL_WHO_LEFT_approved_baseline.fountain` on their scene markers (`#S001#` and so on) and compare the 50 scenes. They are identical.

`THE_GIRL_WHO_LEFT/PACKAGE_STATUS.md` records which documents still carry pre-expansion figures on purpose, and what is missing from the set.
