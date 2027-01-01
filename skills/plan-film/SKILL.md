---
name: plan-film
description: Start a new AI-made animated film, short, sequel or trailer, from the first idea to an approved story, movie vibe, character looks, optional storyboard sketch, script, budget and pilot plan. Use when someone wants to make an animated movie, turn a true story into a film, write a film script or work out what a film would cost.
license: MIT
---

# Plan a film

**First load the `film-rules` skill of this plugin** (if you can't load it by name, read `../film-rules/SKILL.md`). Its budget gate and approvals apply from the first reply. The style, cast and symbols of any example here are examples, not defaults.

## New film or existing film?

Before any question about the story, look at the folder the person is working in, or ask for it.

| What you find | What to do |
|---|---|
| `AGENTS.md` and `FILM-MAP.md` | **Existing film.** Read `AGENTS.md`, the map and the top entry of `CHANGELOG.md`. Say in one line which version it is, and ask what to change. Don't interview again. Continue with the `change-film` skill, or with the skill for the step the film has reached. |
| Film files, but no map | Ask whether this is an existing film. If yes, offer to make the map, the log and `AGENTS.md` first. |
| Nothing | **New film.** Follow "Starting a new film". |
| A sequel or trailer | A new film in its own folder. Copy the approved characters, places and rules from the first film, and leave the first film unchanged. |

## Starting a new film

1. Ask where to save the files, as below. In the same reply, give the budget and invite them to tell the story freely. Once the place is known, create the film folder with `new_film.py`. Then ask the questions that find the missing moments.
2. Repeat the story back, and propose the key moments and two to four symbols, with the reason for each. How to do this is in [capture the story](references/story.md). Read it before the interview.
3. Ask for the movie vibe: sweet, funny, crazy, a fairy-tale musical, talking or not, singing or not. Lock it in a card, as in [the movie vibe](references/vibe.md). It then applies to every scene.
4. Ask for whom it is, by when and how long, and update the budget to match. Agree on the film rules and the title.
5. Ask which existing characters, places or music return. For a sequel, reuse the locked sheets, check ages and changes, and carry the symbols forward with a new meaning.
6. Give a short plan with the seven phases, the pilot act and the updated budget.
7. Generate nothing before the budget, the story and the vibe are approved.
8. Once they are, choose the characters: one simple look for each main character. See "Choose the characters".
9. Then recommend a quick storyboard sketch with those looks. It is optional. See "Storyboard sketch".
10. Build the full characters only after that, whether the sketch was made or skipped.

### Where do you want to save the files?

This is the first question for a new film. Offer:

1. **Locally, on this computer** (first choice). It needs access to a folder on that computer, for example through the Claude desktop app or Claude Code. Ask for the folder, then create the film folder in it.
2. **A cloud folder**, such as Google Drive. Check early what the connection allows. It may refuse large files, and may not replace files the person added. Then the person has to drag some files in themselves.
3. **The files of this Claude project**, if there is one. Tell them the storage limit.

If local access isn't possible, for example on a phone, save online, say so, and copy everything to the computer later. A temporary work folder of the session is never the only copy. Suggest a second copy somewhere else for a film that matters.

## The seven phases

| Phase | Result to approve | Skill |
|---|---|---|
| 1. Story and vibe | Logline, symbols, table of acts, what was invented, the vibe card | this one |
| 2. Choose the characters | One simple look for each main character | `design-cast`, part 1 |
| 3. Storyboard sketch (optional) | The key scenes in order, with those looks | this one |
| 4. Build the characters and places | Locked sheets, expression sheets, line-up, places | `design-cast`, part 2 |
| 5. Script | Scenes in order | this one |
| 6. Plan, budget and pilot | Model choice, real budget, one finished act | this one, then `direct-scenes` and `finish-film` |
| 7. Production | Each act as a draft, then in full quality, then the joined film. At the end, a social media pack if they want one (optional) | `direct-scenes`, `finish-film` |

Stop for approval after each phase.

## The six ideas that matter most

1. **Listen first, then find the film inside the story.** The person tells it freely. You ask about what is missing, choose the key moments, and turn their real details into images.
2. **Direct continuous scenes, then stitch them.** Never animate separate pictures and join them.
3. **Lock before you animate.** The vibe, characters, sizes, places, story order, names and rules are cheap to change as words and pictures, and expensive to change as video.
4. **Finish one pilot act before starting the others,** with music, sound and the join.
5. **Draft cheap, approve, then finalise the same draft.**
6. **Check every face against its approved sheet before showing anything.** Wrong faces are the most frequent complaint.

## Choose the characters

After the story and vibe are approved, and before any sketch, settle one simple look for each main character. It takes about one cheap picture each, so the right characters show up in every sketch and nobody pays for detailed sheets of a character that the story may still lose. Give the cost and get a yes first. How to do it is in part 1 of `design-cast`.

## Storyboard sketch (optional)

> ### ⚠️ Only a quick flow test
> It shows the key scenes and the flow of the story, nothing more. The person should not spend much time on its details. **This note goes at the top of every storyboard you show.**

Recommend it once, after the characters are chosen and before they are built. If the person skips it, go straight to building them from the chosen looks. It must be **cheap** (the cheapest model that is good enough, 12 rough pictures at most, one round) and **accurate** (each prompt has the right characters with their chosen looks, place, time and action, checked against the story before it is sent). Read [the storyboard sketch](references/storyboard.md) before you offer or make one.

## Script

- Write scenes with time, action, feeling, sound, music, and how each connects to the next.
- Track each symbol through the scenes, so none disappears or changes meaning by accident.
- Write every scene inside the vibe card: its humour, its pace, its voices and songs. If there is talking or singing, write the exact words and who says or sings them.
- Follow the order of the approved storyboard, if there is one. The person approves the storyline here.
- Read it as someone who knows nothing: is the reason for each reaction visible just before it, and does every object come from somewhere?

## Plan, budget and pilot

- Check current models, prices and limits. They change often.
- Compare two video models on the two hardest shots, usually an embrace and a wide group shot. If the cheaper one is as good on those, use it. This decision has the biggest effect on cost.
- Budget on finished seconds, including drafts, redos, pictures, music and fixes. Keep about 20% for fixes after the first full viewing.
- Give each part of the film its own allocation, with a list of its planned work, as in "Budget first" of `film-rules`. Every spending report tracks against it.
- Make the pilot act completely. Test its sound on headphones and speakers. Write down the exact recipe, then start the other acts.

Reference from December 2026, to be checked again: Kling 4.5 Preview on Higgsfield for multi-shot scenes (480p draft 1 credit a second, 1080p 2.5), Nano Banana Pro for pictures with exact characters, ElevenLabs Music for the score.
