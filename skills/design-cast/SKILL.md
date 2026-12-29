---
name: design-cast
description: Design and lock the characters and places of an AI-made animated film, with character sheets, expression sheets, a height line-up and place pictures with space maps. Use when creating, fixing or approving a film character, a cast, a set or a location, or when characters look different from shot to shot.
license: MIT
---

# Design the characters and places

**First load the `film-rules` skill of this plugin** (if you can't load it by name, read `../film-rules/SKILL.md`). Agree on a budget before the first picture, and end each batch with the spending report. For places, also read its page on space and camera.

You need an approved story and a locked vibe card first. If either is missing, use the `plan-film` skill.

## Characters

- Take the drawing style, colours and light from the vibe card, and put its line for prompts in every prompt. Don't use storyboard sketches as references.
- Make one at a time, the lead first. Show 2 or 3 options and lock only on an explicit yes.
- Write the features in words, from photos if there are any, with the first locked character as the style reference. If a face is wrong, write a new prompt. Editing the old sheet barely changes a face.
- Ask what matters most about how this person looks: build, smile, hair, glasses. A likeness that is unflattering or off will be rejected, even when it is well drawn.
- For each, lock a full-body sheet and an expression sheet. Add side, sleeping and close views if the script needs them.
- Make a line-up of everyone with heights in centimetres and relative build. It is the size reference for the whole film. Check that adults look like adults next to the others.
- Write an identity card for each: head shape, fur or skin colour, hair, brows, beard, glasses, ears, jewellery, clothes, height next to the others.

## Places

- Lock recurring places the same way. Don't invent furniture in a real room.
- Write a space map for each one: the four walls, what is on each, every fixed object, and where people sit or stand. Lock it with the picture.
- Match places to the vibe card and to the look of the characters. A reference that looks drawn or photographic drags every later edit that way: render it new, using a good film frame as the style reference.
- Check physical sense: seats face forward, vehicles have a visible driver, stairs lead somewhere.

## When something is approved

Save the approved picture in `characters/` or `places/` with a clear name, and write its job id, the identity card and the date of the yes in `AGENTS.md`. Rejected versions stay out of those folders.
