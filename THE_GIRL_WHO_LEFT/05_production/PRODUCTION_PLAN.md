# THE GIRL WHO LEFT, production plan and shot count

## What is in this folder

| File | What it is |
|---|---|
| `shot_breakdown.csv` | One row per shot. Shot ID, scene, act, story day, clock, location, framing, lens, movement, depth of field, duration, who is on screen, wardrobe codes, what happens, the generation prompt, dialogue IDs and the exact lines, ambience, effects, music, sound note, continuity flags. |
| `shot_breakdown.md` | The same shot list written to be read: one block per shot, scene by scene. |
| `continuity_bible.md` | Cast, the six new unnamed parts, wardrobe codes, sixteen locations with fixed geography and light, twenty props with their condition over time, screen direction rules, and what may not drift. |
| `generation_schedule.md` | The shooting order for the short: which beats are moving footage, which are stills, the model and takes for each, and the evening-by-evening plan across the shoot on free capacity, revised to Flow-only. |
| `production_tracker.csv` | Every shot as a tracking row: model class, model assignment, status, character continuity check, location continuity check, dialogue status, audio status, edit status, QC status. |
| `production_tracker.json` | The same tracker as JSON, for a script or a database. |

Nothing in this folder generates footage. The S001 pilot is a separate job.

## The shot count, and how it was calculated

The script-derived picture runtime in the package is **102:28**, or 6,148 seconds across 65 scenes.
That figure is not an assumption; it comes from the package's own timing method, and the shot list
matches every scene to its figure in `scene_index.csv` to the second.

The breakdown lands on **1,051 shots**, an average shot length of **5.9 seconds**.

The number comes from the screenplay, not from a target. The method:

1. Each scene was parsed from the Fountain source into beats: every action paragraph and every dialogue
   block, in order.
2. Each beat was timed with the package's own rates file: dialogue at each character's words per minute
   plus a 0.6 second beat per block, action at 200 words per minute.
3. Each scene's beats were then scaled so the scene matches its published figure exactly.
4. Every dialogue line became a shot unit of its own. Action paragraphs split at sentence breaks into
   units of about 4 seconds, which is roughly one piece of physical business.
5. Units were packed into shots of 3.0 to 8.4 seconds, targeting 6.9, under two rules: a shot does not
   cross from one speaker to another unless both lines are under 3.4 seconds, and a long speech split
   across shots keeps the same setup so it reads as one take with a cut in it rather than as coverage.

The result is 1,051 shots, 323 of which carry dialogue, and between them they place all 306 dialogue line
IDs in the scene index, and no line is split across two shots unless it is longer
than eight seconds.

## The average shot length, and why this one

**5.9 seconds, and it is a compromise I want to name rather than hide.**

The script asks for longer than that. Its action is small and sequential: a dent found by touch, three
stitches touched in order, a latch tried twice, a fold copied. In a cinema of this kind (Reichardt,
early Arnold, the Dardennes on their stillest days) those beats sit in takes of fifteen to forty
seconds, and the audience's attention is held by the frame not changing.

That is not available here. The only generator confirmed on your account produces eight second clips,
so a shot longer than eight seconds means stitching two generations inside one take, and in a film built
out of locked-off frames the join lands exactly where the audience is already looking. Stitching is the
one technique this material cannot hide.

So the ceiling sets the grammar, and the grammar was chosen to protect the style inside it:

- **Locked-off frames, almost no camera movement.** 58 of 1,051 shots move at all (5.5 per cent), and
  those are the exterior walks. A static frame reads as patient; a drifting one reads as coverage.
- **A limited set of setups.** Wide, medium wide two-shot, over-the-shoulder, medium, medium close-up,
  close-up, insert, detail, and two walking setups. Nothing else appears in the film.
- **Long lenses at eye level, never wide-angle interiors.** The rooms are small and the people are
  close; a 24mm in the counter room would make it a sitcom.
- **Cut on the information, not on the emotion.** Every insert exists because a specific fact is in
  someone's hands: the seam, the dent, the third stitch, the tab on the key ring.

If a twelve or twenty second generation becomes available and reliable, this should be re-cut: the same
beats would pack into far fewer, longer shots and the film would breathe the way the treatment describes.
That is a different shot list, not a tweak to this one, and it is worth doing only after the pilot shows
that a face survives eight seconds.

## What this means for money

1,051 shots. At two to three takes per usable shot, that is roughly **2,100 to 3,150 generations** before
a single edit. The planning figure of 1,400 shots was 25 per cent high, so the shot count itself is
better news than expected; the takes are what will cost, and takes are a property of the model's
consistency, not of the screenplay.

The pilot answers that question for the price of a few clips: if Sera's face holds across two shots of
the same setup, the take ratio falls and the whole film gets cheaper. If it does not, no budget fixes it.

## Scene by scene

| Scene | Act | Day | Location | Seconds | Shots | ASL |
|---|---|---|---|---|---|---|
| S001 | 1 | D1 | The lost-property room (counter room) | 135 | 25 | 5.4 |
| S002 | 1 | D1 | Nacre ferry pier | 68 | 11 | 6.2 |
| S003 | 1 | D1 | The Venn kitchen | 139 | 23 | 6.0 |
| N003A | 1 | D1 | The Venn kitchen | 141 | 25 | 5.6 |
| S004 | 1 | D1 | The lost-property room (counter room) | 123 | 20 | 6.2 |
| N006A | 1 | D1 | The back store | 133 | 25 | 5.3 |
| S005 | 1 | D1 | The service landing (outside the inland door) | 84 | 13 | 6.5 |
| N004A | 1 | D1 | The lost-property room (counter room) | 181 | 33 | 5.5 |
| S006 | 1 | D1 | The lost-property room (counter room) | 83 | 14 | 5.9 |
| S007 | 1 | D1 | The back store | 98 | 16 | 6.1 |
| S008 | 1 | D1 | Nacre ferry pier | 108 | 19 | 5.7 |
| S009 | 1 | D1 | The lost-property room (counter room) | 91 | 16 | 5.7 |
| S010 | 1 | D1 | The back store | 107 | 18 | 5.9 |
| N010A | 1 | D1 | The service landing (outside the inland door) | 103 | 18 | 5.7 |
| S011 | 1 | D1 | Upper Reach path | 52 | 9 | 5.8 |
| S012 | 1 | D1 | The Venn kitchen | 111 | 20 | 5.5 |
| S013 | 1 | D1 | Sera's room | 94 | 17 | 5.5 |
| S014 | 2 | D2 | The lost-property room (counter room) | 116 | 20 | 5.8 |
| N014A | 2 | D2 | The shelter at the foot of the hill | 125 | 21 | 6.0 |
| S015 | 2 | D2 | Upper Reach path | 47 | 8 | 5.9 |
| S016 | 2 | D2 | Sandstairs House, vestibule | 135 | 23 | 5.9 |
| N016A | 2 | D2 | Sandstairs House, vestibule | 95 | 16 | 5.9 |
| S017 | 2 | D2 | Sandstairs House, upstairs landing | 121 | 22 | 5.5 |
| S018 | 2 | D2 | Upper Reach path | 51 | 9 | 5.7 |
| S019 | 2 | D2 | The lost-property room (counter room) | 113 | 20 | 5.7 |
| N019A | 2 | D2 | The service landing (outside the inland door) | 138 | 24 | 5.8 |
| S020 | 2 | D2 | The lost-property room (counter room) | 64 | 10 | 6.4 |
| N020A | 2 | D2 | The lost-property room (counter room) | 171 | 29 | 5.9 |
| S021 | 2 | D2 | The back store | 104 | 17 | 6.1 |
| S022 | 2 | D2 | Nacre ferry pier | 65 | 11 | 5.9 |
| S023 | 2 | D2 | The Venn kitchen | 50 | 9 | 5.6 |
| S024 | 2 | D2 | The Venn house front | 54 | 9 | 6.0 |
| N024A | 2 | D2 | The Venn house front | 121 | 21 | 5.8 |
| S025 | 2 | D2 | The lost-property room (counter room) | 102 | 17 | 6.0 |
| N025A | 2 | D2 | The lost-property room (counter room) | 104 | 18 | 5.8 |
| S026 | 2 | D2 | Nacre ferry pier | 85 | 15 | 5.7 |
| N026A | 2 | D2 | The Venn kitchen | 134 | 21 | 6.4 |
| S027 | 2 | D2 | Sera's room | 55 | 8 | 6.9 |
| S028 | 2 | D3 | The Venn kitchen | 66 | 11 | 6.0 |
| S029 | 2 | D3 | Nacre ferry pier | 59 | 11 | 5.4 |
| S030 | 2 | D3 | The lost-property room (counter room) | 61 | 11 | 5.5 |
| S031 | 2 | D3 | The lost-property room (counter room) | 97 | 16 | 6.1 |
| S032 | 2 | D3 | The lost-property room (counter room) | 118 | 19 | 6.2 |
| S033 | 2 | D3 | The back store | 97 | 17 | 5.7 |
| S034 | 2 | D3 | The Venn house front | 52 | 10 | 5.2 |
| S035 | 2 | D3 | The Venn kitchen | 134 | 23 | 5.8 |
| S036 | 2 | D3 | The Venn kitchen | 104 | 18 | 5.8 |
| S037 | 3 | D3 | The Venn kitchen | 70 | 13 | 5.4 |
| S038 | 3 | D3 | Sera's room | 54 | 9 | 6.0 |
| S039 | 3 | D3 | Upper Reach path | 79 | 13 | 6.1 |
| S040 | 3 | D3 | The lost-property room (counter room) | 103 | 16 | 6.4 |
| N040A | 3 | D3 | The lost-property room (counter room) | 116 | 19 | 6.1 |
| S041 | 3 | D3 | The lost-property room (counter room) | 70 | 12 | 5.8 |
| S042 | 3 | D3 | The back store | 99 | 17 | 5.8 |
| S043 | 3 | D3 | The lost-property room (counter room) | 62 | 10 | 6.2 |
| N043A | 3 | D3 | The service landing (outside the inland door) | 80 | 15 | 5.3 |
| S044 | 3 | D3 | The service landing (outside the inland door) | 87 | 16 | 5.4 |
| S045 | 3 | D3 | Nacre ferry pier | 110 | 18 | 6.1 |
| S046 | 3 | D3 | Ferry passenger cabin | 56 | 8 | 7.0 |
| N046A | 3 | D3 | Bracken Quay landing and lane | 117 | 20 | 5.8 |
| S047 | 3 | D3 | Bracken Quay Press | 38 | 6 | 6.3 |
| N047A | 3 | D3 | Room above Bracken Quay Press | 106 | 18 | 5.9 |
| S048 | 3 | D4 | Bracken Quay Press | 81 | 13 | 6.2 |
| S049 | 3 | W3 | Room above Bracken Quay Press | 92 | 15 | 6.1 |
| S050 | 3 | W3 | Bracken Quay post slot | 39 | 7 | 5.6 |

## What resists being broken into shots

Eight places where the shot list is a worse description of the film than the script is. Each is a real
production problem, not a stylistic quibble.

1. **S007, the recognition.** Sera touches the longest stitch first, then the two shorter ones, then tries
   the other hand. The meaning is in the order and in the fact that she does it twice. Cut between the
   three touches and it becomes a montage of a suitcase; hold all three in one insert and the shot is
   doing something no eight second frame quite carries. This shot wants to be a single take of twelve to
   fifteen seconds. In the breakdown it arrives as four shots: an insert of the latches (S007-SH03, 4.6s),
   a medium on the three stitches (S007-SH04, 6.1s), a medium on the three touches (S007-SH05, 7.0s) and
   an insert as she changes hands (S007-SH06, 4.2s). That is the best available compromise under an eight
   second ceiling, and it is the first place to try a stitched take.

2. **S011, S018, S039: the walking scenes with no event.** Three scenes in which Sera goes up a hill and
   does not knock, or comes down it and does not look back. On a shot list they read as filler. They are
   the spine of the film: the choice not to act. They must be shot as held wide frames with her small in
   them, and nothing in the frame may move except her and the wind.

3. **S035 to S037, the confession, across three scenes in one kitchen.** Most of the scene is not
   dialogue; it is a kettle not boiling, a chair pushed in, a cup moved half its width. A shot-per-line
   breakdown over-cuts exactly the passage that must not be cut. The list marks these as medium shots and
   medium close-ups on the lines, but the board should combine two or three of them into one setup on the
   floor.

4. **S016 and S017, Lin at the door.** The force is in what Lin will not say and in Sera not showing the
   receipt until she is asked. A shot list keeps trying to cut to the paper. The paper is not the scene.

5. **S046 and S050, the two endings.** A window with a rail across it, and a brass slot that closes. In
   both, the last thing that happens is a sound, not an image. An eight second generation cannot hold a
   frame for the length these need, so both should be generated as a static plate and extended in the
   edit rather than generated long.

6. **The tide.** It is the film's clock: below the lower stair at S001, climbed at S022, dividing the
   lands at S026, moved a plank at S029, trembling under the step at S045. No per-shot prompt carries a
   water level, so it has to be tracked as a global value per story day or the exteriors will contradict
   each other. The bible records the progression; the tracker does not enforce it.

7. **S049, "Weeks later".** There is no visual marker in the script for the time jump. It has to be carried
   by light, by wear in the room, and by Sera's hands, and it is the only scene where the press-room
   looks lived in. If it is generated the same week as S047 and N047A, it will look the same night.

8. **Dialogue spoken while hands work.** Much of the script's talk happens during physical business, and
   the breakdown gives those lines their own shots because a line is a unit. On the floor, several of
   them belong in the same frame as the hands. This inflates the count slightly and it is the first place
   to consolidate at the board.

## Open items

- **Model assignment is blank in the tracker.** `model_class` records what the shot needs (an 8 second
  image-to-video generation, or a 5 second one); `model_assigned` is empty because I will not invent
  which account or which model each shot goes to before you tell me what you hold. Fill that column and
  the tracker is complete.
- **The pilot is separate.** S001 is being generated on the free allowance by another job. Its result
  decides whether this list is buildable as written.
- **No footage exists.** Nothing in this folder has been generated, and no paid credit has been touched.
