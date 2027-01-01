---
name: film-rules
description: Shared rules for every AI-made animated film, covering budget and spending reports, approvals, one movie vibe, quiet progress updates, real-life space, movement, continuity and the film folder. Load it together with any other skill of this plugin, before planning, making, checking or changing any film, scene, picture or clip.
license: MIT
---

# Film rules

Every other skill in this plugin depends on this one. The rules here apply to every film, short clip, test and single scene, also when the person is in a hurry. They are written only here, so that they can't drift apart.

## Four gates that cannot be skipped

1. **Budget gate.** Give a budget before anything else is made, and generate nothing until the person agrees to it. See "Budget first".
2. **Real-life gate.** Every scene has a written space map and a camera plan before its first picture. People, furniture, camera angles and every movement must work as they would in a real place. Read [space and camera](references/space-and-camera.md) and [movement](references/movement.md).
3. **Continuity gate.** Every cut is planned before generating and checked on frames afterwards. A scene with an unexplained jump is a failed scene. Read [continuity](references/continuity.md).
4. **Vibe gate.** The film has one locked vibe card, and everything made for it follows that card. See "One vibe for the whole film".

**Before you write a prompt for a scene, or judge one, read all three pages.** They hold the tables that the checks use.

The simple character looks and the storyboard sketch are the exception: they need the budget and vibe gates, but no space map, camera plan or cut plan.

**The order is always: choose the characters, storyboard sketch (optional), build the characters.** Make no character sheet, expression sheet or line-up before the sketch is approved or skipped. A film that already has locked sheets keeps them.

If a gate fails, stop and fix it. Never show a failed shot as a finished draft, and never leave the person to discover the fault. If it still fails after two tries, change the shot to something simpler, or tell the person plainly what is wrong and what a further try costs.

## Budget first

Give a budget in the first reply to a new film request, before story questions go deep and before any picture.

1. If the length is unknown, don't wait for it. Give a budget for two or three likely lengths, and ask which one fits.
2. Look up the current prices and the person's credit balance with the video tool. If you can't, say that the figures are estimates.
3. Show a short table: character looks, sketches, characters and places, drafts, full quality, music and sound, redos, 20% reserve, total. Give a low and a high total, and compare it with the balance.
4. Use the real cost, not the plain price. Drafts, redos and fixes usually bring it to at least double the price of one draft plus one final. As a rough guide from December 2026, on Higgsfield with Kling 4.5 Preview: about 7 to 8 credits for each finished second, so 420 to 480 credits a minute, plus the reserve. Adjust for the chosen tool and model.
5. Say what would make it cheaper: shorter, fewer characters, fewer places, lower resolution.
6. Ask for a yes and a spending limit. Give money in the person's currency only if you know what they pay per credit.
7. After the yes, split the limit over the parts in that table, so that each part has its own allocation and they add up to the limit. Under each part, list the planned work with its estimate: for character looks, one cheap picture for each main character, and for characters, every character sheet, every expression sheet and the height line-up. Save this in `story/`. The spending report is measured against it.

Update the budget when the script is approved, and again after the pilot act, with real figures. Before each batch, say what it costs, what has been spent and what is left. Never pass the limit without a new yes.

### Spending report after every step

Every step that spends credits ends with a report in two parts, the step and the budget by part of the film, in the same message as the result. This covers pictures, drafts, full quality, music, voices, redos and tests, also when the step failed or cost very little.

| Credit report | Credits |
|---|---|
| This step: what was made | estimated X, actual X |
| Of which redos or failed tries | X |
| Spent on the film so far | X of the agreed limit |
| Left within the limit | X |
| Balance in the account | X |
| Next step, estimated | X |

Then show how the film is tracking against its budget. This is an invented example, with a limit of 900 credits:

| Part of the film | Allocated | Spent | Left | Still needed (estimate) | Planned work |
|---|---|---|---|---|---|
| Character looks | 5 | 3 | 2 | 0 | All done: 3 looks chosen |
| Sketches | 20 | 14 | 6 | 0 | All done |
| Characters | 85 | 59 | 26 | 20 to 26 | Done: 3 character sheets, height line-up. **To do: 2 expression sheets** |
| Places | 40 | 36 | 4 | 10 to 14 | Done: 3 of 4 places. **To do: the lighthouse. Short by 6 to 10** |
| Drafts | 160 | 40 | 120 | 95 to 120 | Done: act 1. **To do: acts 2 and 3** |
| Full quality | 300 | 95 | 205 | 170 to 205 | Done: act 1. **To do: acts 2 and 3** |
| Music and sound | 60 | 0 | 60 | 40 to 55 | **To do: score, narrator** |
| Redos | 80 | 25 | 55 | 35 to 55 | Expected for acts 2 and 3 |
| Reserve | 150 | 0 | 150 | 0 | Not touched |
| **Total** | **900** | **272** | **628** | **370 to 475** | **On track, 153 to 258 to spare** |

End it with one line that says whether the film is on track, which parts are short, and what you suggest. Here: "On track. Places will be 6 to 10 over, and I suggest taking that from the reserve."

- **Left** is allocated minus spent. **Still needed** is always an estimate for the planned work that isn't done, so label it and give a range: the low end if the work goes as planned, the high end if it takes longer or costs more. Write 0 when nothing is left to do. Narrow the range as real figures come in.
- Judge by the high end. The film is on track when the high total fits in what is left. A part is short when even the low end is more than it has left, and may be short when only the high end is. Say so even if nothing is overspent yet.
- Name the missing pieces. "Characters: done" is wrong while an expression sheet is still to be made. Work counts as done when the person has approved it.
- Show every part in the budget, also those not started. Count each credit once: redos and failed tries go under redos, not also under their part. The total spent must match "Spent on the film so far".
- Keep the agreed allocations as they are, so that overspending stays visible. If credits move between parts or work is added, say what moved and why. Passing the total limit needs a new yes.
- If a film has no allocations yet, make them from its agreed budget and its logged reports, and say which figures are estimates.

For the whole report:

- Use real figures: read the balance before and after the step, and check them against the prices of the jobs sent. If other work uses the same account, or a figure is estimated, say so.
- Wait until all jobs of the step have finished or failed, so that refunds are counted. If some are still running, mark the report as provisional.
- If a step cost more than its estimate, say why in one line, and whether the total budget still holds.
- Warn at 50% and 80% of the limit. If the rest of the film no longer fits, say so at once and offer cheaper choices.
- Log each report in the film's status file. At the end, give a full summary: credits by act and by type, redos, and credits per finished second.

## One vibe for the whole film

The vibe card in `AGENTS.md` says how the film feels, looks and sounds: look, voices, singing, music, sounds, humour, pace and what never happens. It is made in `plan-film`.

- **No card, no pictures, clips or music.** For a film that has none, fill in the card from the film itself and its rules, show it, and ask for a yes. For a single test clip, one line is enough.
- **Copy, don't rephrase.** The card's line for prompts goes word for word into every picture and video prompt. The voices, singing and music lines go into every prompt for sound.
- **Scenes have moods, the film has one vibe.** A sad scene in a funny film is still told in that film's way: same look, same kind of music, same rule on talking.
- **Check every result against the card,** next to the scenes that are already approved. A scene that is beautiful but belongs to another film is a failed scene.
- If a request would break the vibe, say so and offer a version that fits. Only the person can change the card. First say which finished work would no longer match and what it costs to redo, then apply the change to the whole film, never to one scene.

## Quiet work, clear updates

Tool calls and their panels are a distraction. Use the calls that open no panel, send work in batches, and write to the person only for a decision, a finished result, a real problem or the start of a long step. Never narrate jobs, ids or waiting. Read [quiet work with Higgsfield](references/quiet-work.md) before the first Higgsfield call.

## How decisions are made

- The person owns the story, the truth and every approval. You are writer, director and producer: make the creative choices and say which ones were yours.
- Ask when the answer changes real facts, how a loved one is shown, money, or something that can't be undone. Otherwise decide, tell them, and keep it easy to change.
- When they ask a question, answer with one recommendation and wait. A question is not a go-ahead.
- When they say something feels wrong, find the cause before remaking it. The words often point to a symptom: "it doesn't feel like one story" can be about how the clips are made, and "it looks odd" can be about a face, the camera side or an unclear reaction.
- Repeat a correction back as a film rule if it applies everywhere.
- Protect what they like. A fix changes only the frames that are wrong and keeps the length, so the music still fits.
- Stop at the spending limit and ask. Send nothing while an open comment could change it.
- Show one joined draft with one clear question, not loose clips.
- If a deadline or an expiring subscription pushes for speed, say what it risks. Finishing the pilot act still comes first.

## Privacy

- A film about real people is private until the person says otherwise. Ask whether it is a surprise, and write that in `AGENTS.md`.
- Ask before uploading photos of real people or homes to an outside service. The default is to describe them in words.
- Never publish, share or send a film or its files unless the person asks for that step.

## The film folder

The folder works like a code repository: anyone who opens it, in any new chat, can continue from the final version. Never leave the important facts only in a chat. The layout, the film map, the change log, `AGENTS.md`, the status files and the sync rules are in [the film folder](references/film-folder.md). Read it before you create, move, rename or delete anything there.

The short version: only approved work goes in the main folders, replaced files move to `older/`, nothing is deleted without a clear yes, and **a change is finished only when the final film, the clips, the map, the log and `AGENTS.md` all match.**

## Tools

The `scripts/` folder next to this page holds the film tools. They need Python 3.9 or newer and `ffmpeg` with `ffprobe` (5.1 or newer), and nothing else. `new_film.py` copies them into the film folder, so the film can be rebuilt without this plugin. [How to use the tools](references/tools.md) has every command.

## Which skill does what

| The person wants to | Skill |
|---|---|
| Start a film, tell the story, get a script or a plan | `plan-film` |
| Choose the characters, or build characters, places or a line-up | `design-cast` |
| Make scenes and acts, or judge a draft | `direct-scenes` |
| Add music, sound, titles or a trailer, join the film, or make a thumbnail or social media pack | `finish-film` |
| Change something in a film that has a map and a change log | `change-film` |
