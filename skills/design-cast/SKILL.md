---
name: design-cast
description: Choose, design and lock the characters and places of an AI-made animated film, first with one simple look for each main character, then with character sheets, expression sheets, a height line-up and place pictures with space maps. Use when choosing, creating, fixing or approving a film character, a cast, a set or a location, or when characters look different from shot to shot.
license: MIT
---

# Design the characters and places

**First load the `film-rules` skill of this plugin** (if you can't load it by name, read `../film-rules/SKILL.md`). Agree on a budget before the first picture, and end each batch with the spending report. For places, also read its page on space and camera.

You need an approved story and a locked vibe card first. If either is missing, use the `plan-film` skill.

The characters come in two parts, with the storyboard sketch of `plan-film` between them:

1. **Choose the characters:** one simple look for each main character.
2. Storyboard sketch, if the person wants one. It uses those looks.
3. **Build the characters:** full sheets, expression sheets and the height line-up. Then the places.

For a film that already has locked sheets, don't go back to part 1. Only a new main character needs a look.

## Part 1: choose the characters

The aim is to agree on who is who, not to finish anybody. Keep it quick and cheap.

- Only main characters. Side characters and crowds stay in words until part 2. Characters who return from an earlier film keep their locked sheets and need no look.
- Ask what matters most about how each one looks: build, smile, hair, glasses. Then describe the look in two or three lines: kind, age, build, hair or fur, clothes, and one feature everybody recognises. If the choice is open, offer two or three looks in words. That is free.
- Give the cost of the whole set and get a yes. It belongs to "Character looks" in the budget, and is about one cheap picture for each main character.
- Then make **one picture for each**: full body, standing, plain background, one character only, with the vibe card's line for prompts. Use the cheapest image model that is good enough. No expressions, side views, line-up or places yet.
- Show all of them together with one question: "Are these the right characters?" Changing the words is free. Redo a picture only if the character is wrong, not to polish it.
- Save each chosen look in `story/looks/` with its words and the date of the yes. **A look is chosen, not locked:** it guides the sketch and the sheet, and is never a reference for a scene.

If the person doesn't want to pay for these pictures, choose the looks in words. The sketch then works from the words, and characters may differ a little between its pictures.

**Then stop, and offer the storyboard sketch.** If they skip it, go straight to part 2. Skipping the sketch never skips part 1.

## Part 2: build the characters

Start when the storyboard is approved or skipped. Check who is still in the story, build only those, and add what was noted during the sketch.

- Take the drawing style, colours and light from the vibe card, and put its line for prompts in every prompt. Don't use storyboard sketches as references.
- Make one at a time, the lead first. Start from the chosen look: attach it, repeat its words, and make the sheet new in full quality. It must be recognisable as the character they chose. Show 2 or 3 options only if there is no look, or the person wants to change it. Lock only on an explicit yes.
- Write the features in words, from photos if there are any, with the first locked character as the style reference. If a face is wrong, write a new prompt. Editing the old sheet barely changes a face.
- Check the likeness against what the person said matters most. One that is unflattering or off will be rejected, even when it is well drawn.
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
