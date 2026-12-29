# The storyboard sketch

> ## ⚠️ This is only a quick flow test
> **The storyboard only shows the key scenes and the flow of the story. Don't spend much time on its details.** The drawings are rough on purpose. Faces, clothes, light and rooms are designed properly later.
>
> Look at just two things: **Is the story clear? Are the scenes in the right order?**

**Put this note at the very top of every storyboard you show,** above the first picture, translated to the person's language and at least as prominent as here.

It is optional. Recommend it once, right after the story and the vibe are approved, with its cost, because moving a scene is nearly free now and expensive later. If the person says no, go on and don't ask again. Offer:

1. **Sketches** (recommended): one rough picture for each key scene.
2. **Words only:** the same page without pictures, at no cost.
3. **Skip it.**

## Cheap

- Only key scenes: about 6 to 8 for a film of one or two minutes, never more than 12. One picture each, no variants.
- Use the cheapest image model that accepts reference pictures, at its lowest quality and smallest size. Look the price up first. On Higgsfield in December 2026, GPT Image 2.5 at low quality and 1k was quoted at 0.25 credits a picture, before any reference pictures, while the automatic choice was quoted at 1. So 8 sketches cost about 2 credits.
- Give the cost of the whole set and get a yes. It belongs to "Sketches" in the budget.
- Rough pencil or flat colour. No finished light, no texture, no text in the picture.
- One round. Changing the order, the words under a picture, or dropping a scene is free, so do that without drawing again.

## Accurate

A wrong character makes the test useless, and a redo costs as much as the first try. So do the careful work in words, before sending anything.

1. **Write a fact list** from the approved story. For each character: name, kind (person, animal), age, build, hair or fur, clothes, one feature everybody recognises, and height next to the others. For each place: what it is, and two or three objects that matter. Use the locked sheets if they exist. Otherwise take only what the person said, and mark what you made up.
2. **Write one full prompt for each scene.** The image tool remembers nothing from the last picture, so repeat the facts every time, in the same words:

   ```
   Rough storyboard sketch, simple pencil lines, flat light colours, 16:9, one single picture.
   Vibe: <line for prompts from the vibe card>
   Characters, exactly <number>: <name: fact list, height next to the others>; <the next one>
   Place and time: <place, objects that matter, time of day, weather>
   Action: <who does what, who looks at whom, who is left and who is right>
   Feeling: <one word, shown by the pose>
   Camera: <wide, medium or close, and from which side>
   No other people, no writing, no frames.
   ```

3. **Check every prompt against the story before sending.** Right characters and number, right age and clothes at that point in the story, right place, season and time, right object in the right hand, nobody present who wasn't there, vibe line unchanged. Fix the words now: it is free.
4. **Attach references only if they exist:** locked sheets of the characters in this scene, nobody else.
5. **Send one scene first,** the one with the most main characters. If they are right, send the rest together.
6. **Look at every picture before showing it.** Draw it again only if a character, the place or the action is wrong, once at most. If it is still wrong, say so under the picture. Never redo a sketch to make it prettier.

A sketch doesn't need the space map and camera plan of a real scene. Those come with the script.

## The page

Make one page that plays in order, and save it as `story/storyboard.md` with its pictures in `story/storyboard/`. Show it to the person as one page, not as loose pictures:

- the note above, at the very top
- for each scene: number, picture, one sentence on what happens, the feeling, and how it leads to the next scene
- one question at the end: "Is the story clear, and are the scenes in the right order?"

If they start to correct details such as a hat or a wall colour, write it down for `design-cast`, tell them it is noted, and bring them back to the flow. When they approve, write the final order in the story document.

**Sketches are never references for later pictures.** They would drag the rough style and small mistakes into the film.
