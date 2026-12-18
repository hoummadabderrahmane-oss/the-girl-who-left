# THE GIRL WHO LEFT, continuity bible

Version 1, built from the approved package: the feature screenplay (65 scenes), the scene index, the character bible with its reference stills, the story spine and the theme and tone document. This document exists so that someone generating a shot who has never read the script can keep every face, garment, room, object and direction of travel consistent.

Nothing here changes the screenplay. Where the screenplay is silent (a minor character's age, the colour of a coat, which wall the window is on), this document fixes a value so that two shots generated a week apart agree. Those fixed values are marked **new** where the package did not already define them.

## 1. The rules that outrank everything

1. **Mae is never on screen.** No face, shadow, body, hand, handwriting re-enactment, voice, photograph, reverse angle or recipient point of view, in any shot, at any stage, including reference inputs to a generator. Her trace is three physical things: the red stitch in the case handle, the rent receipt, and the note Ada kept. CHAR-MAE is an archive anchor only.
2. **Sera at nine is never depicted and never heard.** She is mentioned once, in dialogue.
3. **No invented people.** No extras, no background customers, no passers-by, no one in a doorway. The script's world is empty of strangers by design: every person who appears has a reason to be there. If a prompt needs a body to fill a frame, the shot is wrong.
4. **No score, no music, anywhere.** The film's sound is cloth, wood, paper, metal and water. Every shot in the breakdown is marked `music: none`.
5. **No flashback, no montage, no letter read by its recipient, no reply, no hint of one.** The film ends on a closed brass slot.
6. **Faces come from the reference stills, not from a prompt.** Every recurring character has four stills in `03_character_bible/references/<name>/`. Identity is carried by the still, and the prompt only confirms it.
7. **The screenplay's words are exact.** Dialogue in the breakdown is quoted from the Fountain source with its `Snnn-Lnnn` ID. No line is paraphrased, added, reordered or cut.
8. **Screen direction is fixed per location** (section 5). Once a room's geography is set, no shot in that room may flip it.

## 2. Cast

Seven named characters, six unnamed speaking parts. Each entry carries the identity phrase that goes into a prompt, the wardrobe codes, the reference stills and what must not drift.

### CHAR-SERA, Sera Venn, 22

- **Identity anchor (prompt phrase):** Sera Venn, 22, Black woman, deep brown skin, close-cropped black coils, large dark eyes, straight brows, broad nose bridge, wide flat-set mouth, thin shoulders, long hands, faint notch in the left eyebrow.
- **Reference stills:** `references/sera/ (sheet, face_front, face_three_quarter, body_front)`.
- **Voice and performance:** Chest-light mezzo, dry clear consonants, 125-145 wpm. Underplays handovers and farewells. No trembling, no glamour light.
- **Wardrobe `WARD-SERA-NACRE`:** open slate-blue canvas work jacket over charcoal crewneck, dark straight trousers, matte black lace-up boots.
- **Wardrobe `WARD-SERA-PRESS`:** slate-blue jacket off, charcoal crewneck, dark straight trousers, matte black boots, no jewellery. The plain undyed work apron is worn on the press floor in S048, and in S049 it is hung on a nail in the room above the press and not worn.

### CHAR-ADA, Ada Venn, 54

- **Identity anchor (prompt phrase):** Ada Venn, 54, deep brown skin with visible living texture, deep-set dark eyes, short coils with silver at both temples, round chin, broad shoulders, settled two-footed stance.
- **Reference stills:** `references/ada/ (sheet, face_front, face_three_quarter, body_front)`.
- **Voice and performance:** Mid-low warm alto, soft iron in the consonants, no forced gravel. Uncomfortable words arrive a beat late.
- **Wardrobe `WARD-ADA-COUNTER`:** open deep olive cardigan over faded cream collarless cotton shirt, dark brown straight trousers, matte black work shoes, no jewellery.

### CHAR-ORIN, Orin Tade, 61

- **Identity anchor (prompt phrase):** Orin Tade, 61, copper-brown skin, close coarse salt-and-pepper moustache, hooded brown eyes, low receding grey hair, tall and wiry.
- **Reference stills:** `references/orin/ (sheet, face_front, face_three_quarter, body_front)`.
- **Voice and performance:** Air-dried mid-low baritone, plain vowels, no stage accent. Holds an answer long enough to check it.
- **Wardrobe `WARD-ORIN-DECK`:** unmarked tan rain shell, collar down, over navy cotton, navy work trousers, brown rubber boots, no cap, no badges.

### CHAR-LIN, Lin Pike, 47

- **Identity anchor (prompt phrase):** Lin Pike, 47, medium-light olive complexion, hazel almond eyes, black centre-parted hair in a low knot with a few greys, single small mole on the left cheek, short sturdy posture.
- **Reference stills:** `references/lin/ (sheet, face_front, face_three_quarter, body_front)`.
- **Voice and performance:** Low-middle register, matter-of-fact rhythm, uncomplicated warmth. Leaves room for Sera to stop talking.
- **Wardrobe `WARD-LIN-HOUSE`:** dark burgundy knit vest over washed grey collarless overshirt, grey trousers, scuffed brown shoes.

### CHAR-ILA, Ila Miro, 29

- **Identity anchor (prompt phrase):** Ila Miro, 29, warm tan complexion, dark brown almond eyes, high cheeks, wide rounded lower face, slightly wavy jaw-length black bob.
- **Reference stills:** `references/ila/ (sheet, face_front, face_three_quarter, body_front)`.
- **Voice and performance:** Middle register, slightly quicker and more exact about an object. Stops so the other person can see the dent.
- **Wardrobe `WARD-ILA-CLAIM`:** plain muted plum waterproof jacket over oatmeal grey crewneck, straight dark jeans, low black walking shoes, no jewellery.

### CHAR-TESS, Tess Harl, 42

- **Identity anchor (prompt phrase):** Tess Harl, 42, light freckled complexion, close-set grey eyes, copper-brown hair in a low braid, narrow chin, broad upright stance.
- **Reference stills:** `references/tess/ (sheet, face_front, face_three_quarter, body_front)`.
- **Voice and performance:** Mid-range alto, bright attack on numbers and instructions. A more distant first phone delivery, same voice and filter.
- **Wardrobe `WARD-TESS-PRESS`:** indigo unmarked apron over stone cotton shirt cuffed at the wrists, dark straight jeans, black plain shoes, forearms bare and unmarked, no jewellery.

### CHAR-MAE, Mae Venn, 48 in story present

- **Never generated, never cast, never referenced as an image.** Archive anchor only: the family resemblance exists in the bible for casting logic, and never becomes evidence inside the film.
- Her trace on screen is three props: `PROP-CASE` (the repair), `PROP-RECEIPT` (the room), `PROP-NOTE` (the address Ada kept).

### The six unnamed speaking parts, **new**, the bible did not cover them

Each appears once, speaks, and is gone. They must not be reused as background in other scenes, and each needs one locked still approved from its first good take so later pickups match.

**CHAR-RIDER, The rider (man with the key ring), 50s**

- Identity anchor: the rider, a man in his fifties, white, weathered outdoor face, grey stubble, heavy build, raw reddened hands, short grey hair flattened by a cap.
- Wardrobe: wet dark olive oilskin coat, collar up, over a grey wool jersey, dark work trousers, boots; flat cap carried in the hand.
- Performance: Plain, unhurried, a man who works outside. Speaks only when the answer is checked.
- Reference stills: no still yet; lock from first approved take (see bible, new cast).

**CHAR-CLERK, The port clerk, 30s**

- Identity anchor: the port clerk, a man in his thirties, white, close-shaven, narrow face, slight forward stoop, a pencil behind his ear.
- Wardrobe: navy port-issue zip jacket with no insignia, pale grey shirt, dark trousers, black shoes, flat cap.
- Performance: Official, correct, faintly impatient. Reads the sheet before the person.
- Reference stills: no still yet; lock from first approved take.

**CHAR-SHELTER, The man at the shelter, 70s**

- Identity anchor: an old man in his seventies, white, thin white hair, deep-lined face, slight frame, both hands resting on his knees.
- Wardrobe: good dark grey wool overcoat, brown scarf, dark wool trousers, polished brown leather shoes, a dark walking stick.
- Performance: Slow, exact, courteous. Corrects a word rather than an intention.
- Reference stills: no still yet; lock from first approved take.

**CHAR-BOY, The delivery boy, 14**

- Identity anchor: a boy of about fourteen, white, rain-dark hair, thin face, red hands, a service crate on a handcart.
- Wardrobe: navy anorak, hood down, grey hoodie underneath, dark jeans, wet trainers.
- Performance: Quick, transactional, one beat of curiosity.
- Reference stills: no still yet; lock from first approved take.

**CHAR-WOMAN, The woman in the rain hood, 40s**

- Identity anchor: a woman in her forties, white, a navy rain hood up over light brown hair, round face, a cloth bag over one forearm.
- Wardrobe: navy hooded rain coat, dark trousers, black boots, cloth tote bag.
- Performance: Direct, practical, no ceremony about the object.
- Reference stills: no still yet; lock from first approved take.

**CHAR-DECKHAND, The Bracken Quay deckhand, 30s**

- Identity anchor: a deckhand in his thirties, white, broad, cropped dark hair, a mooring line taken hand over hand.
- Wardrobe: dark navy waterproof jacket, work gloves, dark trousers, black boots.
- Performance: Calls the instruction without looking up from the line.
- Reference stills: no still yet; lock from first approved take.

## 3. Wardrobe and continuity per character

| Code | Character | Scenes | Notes |
|---|---|---|---|
| WARD-SERA-NACRE | Sera | S001 to S047, the ferry cabin S046 and the post slot S050 | Jacket stays on her across the ferry. Boots matte black, no jewellery, no watch. |
| WARD-SERA-PRESS | Sera | S048, S049 | Jacket off, charcoal crewneck, forearms bare. The work apron is **worn** in S048 and **hung on a nail, not worn**, in S049. A small dry ink line on the right thumb **only** where the script says it (S049). |
| WARD-ADA-COUNTER | Ada | S001–S045 | Same cardigan throughout: deep olive, open. Silver at both temples, never hidden by a hat or a hood. |
| WARD-ORIN-DECK | Orin | S002, S008, S022, S026, S029, S041, S044, S045 | Tan rain shell, collar down, no cap, no badges, no rank markings. |
| WARD-LIN-HOUSE | Lin | S016, N016A, S017 | Burgundy knit vest, grey overshirt, grey trousers. The screw goes from the stair tread to the dish by the door to her apron pocket. |
| WARD-ILA-CLAIM | Ila | S004, S019, S032 | Muted plum waterproof jacket. No jewellery. |
| WARD-TESS-PRESS | Tess | S047, N047A, S048 | Indigo apron, sleeves cuffed, forearms bare and unmarked. On the phone in S003 and S030 she is heard, not seen. |
| WARD-RIDER | the rider | N004A, N020A | Wet dark oilskin coat, cap carried in the hand, never worn indoors. |
| WARD-CLERK | the port clerk | N010A | Navy port jacket, no insignia, flat cap, pencil behind the ear. |
| WARD-SHELTER-MAN | the man at the shelter | N014A | Good dark grey overcoat, brown scarf, walking stick hooked over the bench arm. |
| WARD-BOY | the delivery boy | N016A | Navy anorak, hood down, rain-dark hair, wet trainers. |
| WARD-WOMAN | the woman in the rain hood | N025A | Navy hooded rain coat, cloth tote bag. |
| WARD-DECKHAND | the deckhand | N046A | Dark navy waterproof jacket, work gloves. |

Wardrobe changes only where the table says so. Nothing gets cleaner, tidier or better lit as the film goes on; the counter room gets emptier, and that is the only large change in the frame.

## 4. Locations

Sixteen locations. Each entry gives the room as a prompt phrase, the geography that may not flip, the light by time of day, the palette and the sound bed.

### LOC-COUNTER, The lost-property room (counter room)

- **As a prompt phrase:** a small ferry lost-property room with pale scrubbed boards, a long wooden counter, shelves of labelled cartons and a closed window looking at the water.
- **Geography, fixed:** Window wall is frame LEFT (water side). Public door to the pier is frame RIGHT. Inland door to the service landing is at the BACK, frame right. Back-store doorway is at the BACK, frame left. Public side of the counter is the camera side; Ada works behind it, frame right. Sera's shelf is the low one under the window.
- **Light:** morning, flat cool north daylight through the closed window, no direct sun, dust suspended; late morning, cool window light with the first warmth in it, shadow of the frame across the boards; midday, high pale midday light, the room slightly under-lit, window a bright rectangle; early afternoon, flat grey-bright light, one bead of water on the window frame; afternoon, light going off the window, the room lit mostly from the back; late afternoon, low amber light through the window, long shadows on the boards; evening, one shaded bulb over the counter, warm pool on the wood, dark beyond it.
- **Palette:** cool grey-blue walls, pale boards, buff cardboard, one red clip as the only saturated object.
- **Sound bed:** room tone, water outside, wood taking weight, paper.

### LOC-BACK, The back store

- **As a prompt phrase:** a narrow back store stacked with old paper boxes and a long open rack, a high dirty window, dust on everything.
- **Geography, fixed:** High window at the BACK. Crate stacks frame LEFT. The long rack stands across the doorway, frame RIGHT. The camera comes in from the counter room, so the doorway is behind camera.
- **Light:** morning, one shaft of daylight from the high window, dust visibly turning in it; late morning, the shaft moved down the wall, most of the room in shadow; midday, bars of daylight angling over the boxes, the darkest interior in the film; afternoon, flat grey light from the high window, colours gone; evening, a single bulb, warm, everything beyond it black.
- **Palette:** brown paper, grey dust, one green case, dull nickel.
- **Sound bed:** close room tone, dust, cardboard, a drawer running somewhere beyond the wall.

### LOC-SERVICE, The service landing (outside the inland door)

- **As a prompt phrase:** a narrow stone landing just wide enough for two luggage carts side by side, a low rail, the inland side of the ferry buildings.
- **Geography, fixed:** The inland door is frame LEFT. The transfer corner is frame RIGHT, where carts and cartons are stacked. The low rail runs along the BACK. The lane to the town climbs away at frame right.
- **Light:** morning, flat overcast daylight, wet stone, no shadow; late morning, bright overcast, stone drying in patches; afternoon, low grey light, wind in the air; late afternoon, the landing in shade, the lane behind it still lit; evening, last daylight off the stone, windows yellow.
- **Palette:** grey stone, green paint on the door, wet dark joints.
- **Sound bed:** wind around the corner, gulls distant, a trolley wheel on stone.

### LOC-PIER, Nacre ferry pier

- **As a prompt phrase:** a board walk on timber piles, a painted gate and gangway, the estuary water moving under the boards.
- **Geography, fixed:** The gate and gangway are frame LEFT. The board walk recedes frame RIGHT toward the town. Water is beyond the rail, BACK. The notice frame is on the gate post.
- **Light:** morning, low silver morning light off the water, everything damp; early afternoon, flat bright overcast, water pale; afternoon, grey light with the tide up, wind; dusk, blue dusk, the ferry's windows the only warm lights; evening, near dark, one lamp on the gate.
- **Palette:** grey-green water, weathered timber, chalk white, one rust-red rail.
- **Sound bed:** water under the boards, halyards, an engine idling felt through the timber.

### LOC-KITCHEN, The Venn kitchen

- **As a prompt phrase:** a narrow kitchen with a varnished table, a front window at child height, a stove, a wall phone and a broom drawer.
- **Geography, fixed:** Front window is frame LEFT, the street beyond it. Table centre frame. Stove and back door frame RIGHT. Wall phone and the narrow drawer by the broom are on the BACK wall, frame right. Ada sits with her back to the stove; Sera sits with the window at her shoulder.
- **Light:** morning, early brightness on the sill before it reaches the floor, cool interior; late afternoon, slate-coloured light across the cupboards, the window the brightest thing; evening, one shaded lamp beside the wall, the table in a small warm pool, the rest dark; midday, flat white midday light, the kitchen plain and unflattering; night, lamp only, the window black, one warm pool.
- **Palette:** varnished brown wood, cream walls, blue ticket, one blue cup.
- **Sound bed:** kettle, pipes in the wall, a chair on boards, the street faint.

### LOC-SERA-ROOM, Sera's room

- **As a prompt phrase:** a small unpainted room with a narrow bed, a folding chair, a shallow tin and a charcoal canvas duffel.
- **Geography, fixed:** Bed along the LEFT wall. Window at the BACK, dark. Chair frame RIGHT. Door at frame right foreground.
- **Light:** night, one low lamp, the room mostly shadow, the bed the brightest plane; early afternoon, flat daylight from the back window, no warmth.
- **Palette:** bare boards, charcoal canvas, one red thread.
- **Sound bed:** water in the house pipes, a chair taking weight, cloth.

### LOC-PATH, Upper Reach path

- **As a prompt phrase:** a narrow stone lane climbing between brick retaining walls and low house fronts, a low rail at the bend.
- **Geography, fixed:** The lane climbs from frame RIGHT (ferry side, below) to frame LEFT (Upper Reach, above). The low rail is on the uphill side, frame LEFT. Water is behind camera at the bottom.
- **Light:** morning, cloud dropped into the lane, wet stone, no direct light; late afternoon, low sun raking the top of the wall, the lane in shade; early afternoon, flat grey, a breeze moving paper.
- **Palette:** wet grey stone, dark brick, one pale rectangle of sky in a window.
- **Sound bed:** boot soles on stone, water under the stones, wind in a gate.

### LOC-SHELTER, The shelter at the foot of the hill

- **As a prompt phrase:** an open shelter with a tin roof, a bench and a notice board at one end, at the foot of the lane.
- **Geography, fixed:** Bench along the BACK wall under the tin roof. Notice board frame LEFT. The lane splits behind camera: one way along the wall, one way climbing.
- **Light:** morning, flat overcast under the tin roof, the lane behind it brighter.
- **Palette:** grey tin, dark bench, wet ground.
- **Sound bed:** rain off a cart handle, tin roof, water in the drain.

### LOC-SAND-ENTRY, Sandstairs House, vestibule

- **As a prompt phrase:** a plain stone vestibule with an inner door, a stair rising behind it, a hall table and a dish by the door.
- **Geography, fixed:** Outer door frame LEFT (the lane). Inner door and stair frame RIGHT. Hall table and outgoing tray on the BACK wall. The stair climbs away from camera, right to left.
- **Light:** morning, grey daylight through the door glass, the stair in shadow.
- **Palette:** stone grey, dark wood, maroon knit as the one colour.
- **Sound bed:** a screw in a dish, rain on stone, footsteps above.

### LOC-SAND-LAND, Sandstairs House, upstairs landing

- **As a prompt phrase:** a narrow landing with one low plain door standing ajar, folded clean sheets on a shelf, a landing light.
- **Geography, fixed:** The room door is frame RIGHT, ajar. The stair comes up at frame LEFT. The shelf of sheets is on the BACK wall.
- **Light:** morning, one landing bulb and grey daylight from the stairwell.
- **Palette:** off-white sheets, dark stained wood, bare bulb.
- **Sound bed:** a loose stair tread, the lane outside, a door on one hinge.

### LOC-VENN-EXT, The Venn house front

- **As a prompt phrase:** a narrow house front on a sloping street, one step, a broad sill at child height, a wicker basket by the wall.
- **Geography, fixed:** The door is frame RIGHT of the step, the window frame LEFT of it. The street runs away frame LEFT downhill.
- **Light:** late afternoon, low sun on the top of the pane, the step in shade; evening, blue evening, the window lit from inside; midday, flat white midday, no shadow on the step.
- **Palette:** grey render, green door, brown wicker.
- **Sound bed:** wind between houses, a cart wheel on a wall, the street.

### LOC-CABIN, Ferry passenger cabin

- **As a prompt phrase:** a plain ferry cabin with a bench seat, a large window and a green painted rail outside it.
- **Geography, fixed:** Window fills the frame, the pier and water beyond it. The bench runs under the window. The cabin door is behind camera, frame right.
- **Light:** dusk, blue dusk through the window, the cabin unlit, the last warm colour on the case.
- **Palette:** blue-grey, worn vinyl, one long red stitch.
- **Sound bed:** engine note lowering, a bench creak, water along the hull.

### LOC-BRACKEN, Bracken Quay landing and lane

- **As a prompt phrase:** a stone landing of a darker, differently laid stone than Nacre, a lane running between two walls, an unloading apron at the end of it.
- **Geography, fixed:** The landing and mooring bollard are frame LEFT. The lane runs away from camera toward the apron. The blue press door is at the far end, frame RIGHT.
- **Light:** evening, late blue evening, one light at the end of the lane, wet stone.
- **Palette:** dark grey stone, ink, one warm globe over the blue door.
- **Sound bed:** water at the pilings, a trolley on stone, a press running irregularly.

### LOC-PRESS, Bracken Quay Press

- **As a prompt phrase:** a working letterpress floor with a long paper table, stacks of sheet, a hand press and an unmarked stone wall outside.
- **Geography, fixed:** The paper table runs frame LEFT to RIGHT. The press is at the BACK. The blue door is frame LEFT, opening onto the apron.
- **Light:** night, one warm globe over the door, the work floor lit by a single bulb; pre dawn, one square of window going grey, the pile still in shadow.
- **Palette:** ink black, paper white, indigo apron, warm globe.
- **Sound bed:** the press taking up an irregular rhythm, paper, metal type.

### LOC-PRESS-ROOM, Room above Bracken Quay Press

- **As a prompt phrase:** a narrow room under the roof with a bed, a worktable, one shelf, a jug and basin and a window onto the lane.
- **Geography, fixed:** Bed along the LEFT wall. Worktable under the window at the BACK. Shelf frame RIGHT. Door at frame right foreground.
- **Light:** night, one bulb, the window black, the room quiet; evening, last daylight from the window, one sheet of paper catching it.
- **Palette:** whitewash, dark roof timbers, green case, red stitch.
- **Sound bed:** the press below through the floor, a clock, the lane.

### LOC-POST, Bracken Quay post slot

- **As a prompt phrase:** a dull brass letter slot set in a closed post room wall, a frosted pane, the lane behind.
- **Geography, fixed:** The slot is centre frame at chest height. The frosted pane is above it. The lane recedes frame LEFT.
- **Light:** evening, last light on the brass, everything else in blue shade.
- **Palette:** dull brass, blue evening, dark stone.
- **Sound bed:** almost nothing: lane quiet, paper on brass, one shallow click.

## 5. Screen direction and the 180° line

- **The counter room.** The window is frame left, the public door frame right, the inland door at the back right. Sera works the window end of the counter, Ada the till end. Sera is frame right of Ada in every two-shot in this room, for the whole film.
- **Crossing the counter.** When one of them comes round to the public side, she comes round the right-hand end, and the camera does not cross the counter to follow her. The counter is the line.
- **The back store.** Entered from the counter room, so the doorway is behind camera and the high window is at the back. The rack stands across the doorway on the right. The crate stacks are on the left.
- **The service landing.** Inland door frame left, transfer corner frame right, low rail at the back. Carts always face the way out, and are turned that way on camera (S005, N019A).
- **The pier.** Gate and gangway frame left, board walk receding right, water beyond the rail. Sera always approaches the gate from the town side, i.e. from frame right.
- **The kitchen.** Window frame left, table centre, stove and back door frame right. Ada sits with her back to the stove; Sera sits with the window at her shoulder. This holds in S003, N003A, S012, S023, N026A, S028, S035, S036, S037.
- **Sera's room.** Bed along the left wall, window at the back, chair frame right, door frame right foreground.
- **The Upper Reach path.** The lane climbs from frame right (the ferry, below) to frame left (Upper Reach, above). The low rail is on the uphill side. On the way down, she takes the other side of the rail (S011).
- **Sandstairs House.** Outer door frame left, stair frame right, climbing away right to left. The upstairs landing has the room door frame right and the stair arriving frame left.
- **Bracken Quay.** Landing and bollard frame left, lane running away from camera, blue press door at the far end frame right. The room above the press has the bed left, the worktable under the window at the back, the shelf right.
- **Eyelines.** Never matched to camera. A person looking at another person looks off the far edge of the frame, not at the lens. No shot in this film looks down the lens except by accident of a mirror, and there are no mirrors.
- **Camera height.** Eye level or seated eye level. No high angles, no low angles, no dutch. The camera is a person standing quietly in the room at the height of the person being watched.

## 6. Props and their condition over time

Twenty props carry the film's information. Each one changes state on screen, and the change is the story: the case goes from dusty to opened to repacked to carried; the tin goes from refused to found to claimed; the jar goes from Ada to Sera and back to the shelf.

### PROP-CASE, Mae's suitcase

- **Object:** small dark olive-green suitcase, two dull nickel latches, brown leather handle with one crooked repair: three red stitches at the shoulder seam, the third longer than the other two, the repair slightly off square.
- **Condition track:** S007 dusty, closed, tag curled beneath it / S014 opened, contents laid out on a pale tray / S033 closed on both latches, back on the crate, receipt still in the sleeve / S042 repacked with Sera's samples and clothes, new paper tag in Sera's hand, old tag kept inside / S044-S050 carried by the mended handle, stitch resting between her fingers / S049-S050 closed on the press-room shelf, handle out.

### PROP-TIN-A, The wrong tin

- **Object:** grey tin that looks green where it was handled, old blue tape on the lid, seam running all the way across the base, no shallow dent.
- **Condition track:** S004 lifted from the back store, shown to Ila, refused / S006 left on the counter shelf with a clean slip under it / S021 handled again in the rack / S032 stays behind, drying on a folded strip.

### PROP-TIN-B, Ila's grandfather's tin

- **Object:** grey tin, green where it was handled, shallow dent under the hinge, blue tape on the lid, cards inside arranged in a soft slope.
- **Condition track:** S021 found by touch in the dark corner of the rack, lamp light turning it green then grey then green / S032 opened for Ila, tape lifted and folded back on itself, claimed and carried out in a press-flat sack.

### PROP-LID, The kettle lid

- **Object:** small tin kettle lid, its handle the shape Ila demonstrates, carried in a cloth sack.
- **Condition track:** S004 only, in Ila's hand and on the counter, never touched by Sera.

### PROP-KEYS, Key tin and rings

- **Object:** shallow key tin with small envelopes, flaps folded back; one ring with a shed key bent twice like a step, worn smooth on the inside of the second bend; a second empty ring hanging off it and a small brass locker tag that is not a key.
- **Condition track:** N004A tin open on the counter, one ring lifted below the counter edge / N020A the old paper strip that records the second key's return / S044 the single counter key handed to Orin and hung on an empty hook.

### PROP-CLAIM, Claim strips, receipt book, ledger

- **Object:** narrow clean paper strips, a receipt book with ruled columns, a heavy flat ledger with a dried brown ink drop on one page, a paper weight, a red wooden clip.
- **Condition track:** S001 strips built with the oldest against the front edge / N004A one key written as returned, one written as still out / N020A a late return written under a wrong line, nothing crossed out / S040 the last page closed / S041 the final figure with another figure beside it.

### PROP-BOARD, The day board and the notice

- **Object:** folded wooden day board with movable wooden squares; the counter notice turned face down, printed WEDNESDAY-FRIDAY. FINAL CLAIMS. FRIDAY CLOSE 17:00.
- **Condition track:** S001 three workdays on the notice, one square moved near left to near right / S031 the square in its last slot, notices coming off the window / S043 the old corner of the Friday notice clipped to the board / N043A a dead label pinned inside the board.

### PROP-CART, The blue luggage cart

- **Object:** plain blue metal luggage cart, two hard wheels, a rubber foot on the frame, a square tag; the left wheel complains when its weight comes back.
- **Condition track:** S005 blue cart at an angle to the others, tag facing the wall, turned right way out / S019 folded cart returned by Ila with a green deposit slip on a red clip / N019A taken through the inland door over a steel plate, stone worked out of the foot with a pin / S044 the last carton by the wall, the cart gone to the port.

### PROP-BELL, The desk bell

- **Object:** small desk bell with a black rim, its plunger worn bright.
- **Condition track:** S031 moved nearer the edge, then nearer the counter, then to the middle / S043 lifted, set on the white-painted mark, brought back, wrapped in a dry towel and taken home by Ada.

### PROP-JAR, The household jar

- **Object:** glass jar with a screw lid and a label, holding loose change; a folded note held apart by a slack rubber band.
- **Condition track:** N003A only: counted, weighed, label turned to face Sera, note returned to Ada's pocket, jar back on the shelf with the label to the wall and turned round again on Ada's way past.

### PROP-TICKET, The ticket and the offer

- **Object:** blank blue ferry ticket; printed offer letter with a weekly wage, a room above the work floor and a first reporting time of 05:30 Saturday; folded to the width of the ticket.
- **Condition track:** S003 folded together into an inside pocket / S013 laid flat on the folding chair / S028 pressed flat, re-pocketed in full view / S045 separated at the gate and punched once / S046 flat in the folds of the letter on the cabin bench.

### PROP-RECEIPT, The rent receipt

- **Object:** thin pale receipt from the lining sleeve of the case: a room at Sandstairs House, Upper Reach, occupant written as M. Venn, a note about stair use at the bottom.
- **Condition track:** S014 found in the lining sleeve and unfolded over the tray / S015-S020 the copy in Sera's pocket, creased, damp, a wet corner torn away / S042 the original moved deeper into the sleeve and left there.

### PROP-NOTE, Mae's note

- **Object:** old envelope with a small folded note in faded ink: ADA. ROOM 3, SANDSTAIRS HOUSE, UPPER REACH. THE BELL MARKED BACK WORKS. LEAVE ANYTHING THERE WITH LIN. MAE..
- **Condition track:** S036 taken from the narrow drawer by the broom, laid open end first / S037 read, folded on its existing crease, returned to the drawer with nothing over it.

### PROP-DUFFEL, The charcoal duffel

- **Object:** charcoal canvas duffel, webbing frayed where it left the buckle, one strap end loose; mended with linen thread through the doubled webbing, four stitches, tied off underneath.
- **Condition track:** S013 packed in three piles / N026A the frayed end folded back and stitched / S027 open on the floor, half empty / S038 repacked with samples / S040 set on the dry end of the mat / S042 folded to the size of the case and fitted beside the sweater.

### PROP-MEND, The mending tin

- **Object:** small tin of mending things: needles, a card with two kinds of thread wound on it, a thimble worn bright.
- **Condition track:** N026A only, open on the table, the linen thread taken and the rest wound back on the card.

### PROP-SHALLOW, Sera's shallow tin

- **Object:** small shallow tin, only flat things inside: a button held in cotton, a bit of red thread with two loose turns on a scrap of card. No photograph..
- **Condition track:** S013 opened, the red thread put beside her finger, shut / S027 not opened again.

### PROP-PARCEL, The shoebox parcel

- **Object:** parcel the size of a shoebox tied with cord, a paper label pasted on the top with an address that is not the counter's; a knot at the top and a loop on the side.
- **Condition track:** N010A set on the dry end of the shelf, label up, one loop pulled tighter / N014A handed to the man at the shelter, the loop worked round to the side away from his buttons.

### PROP-BASKET, The wicker basket

- **Object:** old wicker basket, two nails standing up on the rim, one that presses down and one that will not.
- **Condition track:** S024 turned so the rough side faces the wall, the door swung into its rim / N024A carried between two pairs of hands / S034 moved sideways by its rim and set down without rocking.

### PROP-TOWEL, The drying towel

- **Object:** plain yellow drying towel.
- **Condition track:** S033 folded by two pairs of hands / S040 an old stamp's imprint folded to the inside / S043 wrapped round the bell.

### PROP-PRESS, Press paper and the line

- **Object:** stacks of uncut sheet, a light line worn in the paper table's wood, a clean board used as a weight.
- **Condition track:** S048 four piles to the line before Tess starts; the light moved an inch so Sera can use it.

### The tide, a clock and not a background

The water level is the film's only clock that isn't a clock face. It appears at S001 (below the lower stone stair), S022 (climbed since yesterday), S026 (the water divides the lands), S029 (the drift line moved by a plank), S045 (a pool under the first step trembles). Any exterior at the pier or the landing must be generated with the level of its story day, not a generic sea. Day 1 low, Day 2 higher, Day 3 highest at dusk.

## 7. What must not drift between shots

- Coil height, cheek width and skin tone on Sera in cool light. Her hair does not grow or change texture across the three days or the weeks-later scene.
- Ada's silver temples. If a generator gives her a full head of grey, the shot is wrong.
- The third stitch in the case handle is longer than the other two and slightly off square. It is visible in every shot of the handle, and it is the one detail the audience is asked to recognise.
- The two tins are different objects: the wrong one has a seam all the way across the base and no dent; Ila's has a shallow dent under the hinge. They never swap.
- The bell's black rim, the red clip, the blue cart's complaining left wheel, the basket's two nails (one presses down, one does not), the chipped cup with no handle.
- The room gets emptier in a fixed order: cartons, then the rack, then the claim shelf, then the last carton, then the bell. No shot may show a carton that a later scene has already removed.
- Sera's left hand is the one she takes things with when she is careful; she is right-handed and verifies a join twice with her fingertips before moving once. Keep the hands consistent between shots of the same action.

## 8. How to use this bible with a prompt

Every prompt in the shot breakdown already carries the location phrase, the identity phrase, the wardrobe and the light. This document is what you check the result against, and what you use when you have to write a new shot the breakdown does not cover:

1. Take the identity anchor for each person in frame, word for word from section 2.
2. Take the wardrobe code from section 3, and check it against the scene number.
3. Take the location phrase, geography and light from section 4 for the story day and time of day.
4. Take the prop state from section 6 at that scene number, not from an earlier scene.
5. Check the frame against section 5 before generating: if the window is on the right, the shot is wrong.
6. Nothing from Mae. Nothing invented. No music.

