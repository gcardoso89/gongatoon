---
name: direct-scenes
description: Make the scenes and acts of an AI-made animated film as continuous directed videos, with correct camera, movement and continuity, from cheap draft to full quality. Use when generating, prompting, checking or fixing film scenes, shots or clips with tools such as Higgsfield, Kling, Veo or Runway.
license: MIT
---

# Direct the scenes

**First load the `film-rules` skill of this plugin** (if you can't load it by name, read `../film-rules/SKILL.md`), **and its three pages on space and camera, movement, and continuity.** No scene is prompted without them, also when it is a single test clip.

You need a locked vibe card, approved characters, places and a script. For a quick single scene, agree on the budget, write a few lines for each of these, and continue.

## Why this method

Animating a separate picture for each shot and joining the clips looks like a slide show: people don't walk towards each other before they hug, and the shots don't belong to one story. Direct each scene as one continuous video, then stitch the scenes.

| Situation | Do this |
|---|---|
| A normal scene | One directed video of about 5 to 20 seconds, with several camera angles and numbered, timed shots |
| The same place and action go on | Start the next video from the last frame of the one before |
| The person wants no visible cut | One single take |
| Two known moments must connect | Give a start and an end picture, only if the characters have the same size in both |
| A jump in time or place | A deliberate cut, dissolve, map or fade, with a scene that prepares it |
| One bad shot in a good scene | Replace only that shot, with the same length |
| A split screen | One video with both halves. Good halves of different takes can be joined |

Single pictures are still needed, as **references** for faces, places and starting positions. They are not the film.

## Steps for each act

1. List the actions from beginning to end, including the linking movements: they see each other, walk, stop, hug. Write the space map, the camera plan, the movement line and the handover line for each cut.
2. Make an exact still for the start of each scene and for each new camera angle, with the right faces, sizes, clothes and place. Fix it while it is cheap.
3. Draft the scenes in low resolution.
4. Check them with "Check before showing anything". Redo only what is wrong.
5. Stitch the act: trim to the action, match position, direction, light and sound across each cut, add temporary music.
6. Show the joined act and wait for a yes.
7. Finalise the approved draft job in full resolution. A new generation gives a different take.
8. Check the finals again, especially close-ups, and stitch with the same cuts.

## Prompting that works

- Order: references, characters, place, movement, style, timed shots, sound. The style is the line for prompts from the vibe card, word for word. Talking, singing and pace follow the card too.
- Few references: the characters in the scene, the place, the exact still. Attach nobody who is absent, because they will appear.
- Put each character's sheet and expression sheet first, and repeat the identity card in words.
- Say where people are, what they do in order, where they look, which side the camera is on, and what must not happen.
- For silent scenes write mime with closed lips. "Tells a story" makes characters talk.
- Avoid naming unwanted things. A word such as "bakery" can appear as a sign.
- Harmless scenes are sometimes refused by the safety filter. Describe the moment more simply and gently. If it is still refused, change the shot.

## Fixes that work

- Wrong heights: paste cut-outs from the line-up at the right size and let the image model finish the picture.
- Soft picture: make it again in full resolution. Never enlarge a draft or hide a problem with a tint.
- Wrong fur or hair colour: correct the start picture. Heavy recolouring wipes out the texture.

## Check before showing anything

Look at extracted frames, about 8 a second for movement and full size for close-ups. Put each face beside its approved sheet.

- [ ] Every face, hair, beard, glasses, ears, hands, clothes and colour matches the sheet
- [ ] Heights and builds match the line-up, and nobody shrinks or grows
- [ ] Everyone who should be there is there, and nobody extra
- [ ] The room keeps its sides, and the view behind matches the place
- [ ] Every shot matches the space map: right wall behind each person, and everyone faces what they would face in real life
- [ ] The camera stays on one side of the action, and left and right don't swap
- [ ] Characters face and get closer to what they are going to, and vehicles move nose first
- [ ] The landscape in windows moves towards the back of the vehicle, at a matching speed, and stops when it stops
- [ ] Last and first frames were compared at every cut, with no unplanned jump in position, pose, objects, light or place
- [ ] The video model added no cuts of its own
- [ ] Objects don't appear, vanish or change colour
- [ ] Forbidden movements, talking and looks at the camera are absent
- [ ] Allowed words are spelled correctly, and there is no stray text
- [ ] The emotion reads at once, and its reason was visible
- [ ] The look, voices, humour and pace match the vibe card and the acts before and after
- [ ] Each cut continues the action, or is a planned change of time or place that the viewer understands at once
- [ ] The spending report for this step is ready to go with the result

If a face, the space or a cut is known to be wrong, fix it before showing the draft.

After the act is joined, `cut_sheet.py` (in the film's `tools/`) puts the last and the first frame of every cut side by side.

## When an act is approved

Save the clips and the finished act in `scenes/`, fill in the map rows with the job ids, add the act to `film.json`, write a log entry, and give the spending report. Continue with the `finish-film` skill for its sound, music and the join.
