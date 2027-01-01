# AGENTS.md: start here

This folder holds the animated film **"{{TITLE}}"** and works like a repository. Read this page first, then `FILM-MAP.md`, then the top entry of `CHANGELOG.md`, which has the current version.

**The usual job is one small change.** Change only what was asked. Everything else in the film is approved and must stay as it is.

It was made with the plugin "gongatoon". If its skills are available, use `change-film`.

## Privacy

<Is the film a surprise, and until when? Who may see it? Without an answer here, treat it as private: don't publish, share or send it.>

## What is where

| Path | What it is |
|---|---|
| `film.json` | Format, version, order of the acts, music and levels |
| `film-map.csv` | Every shot with its frames and clip. Edit this one |
| `FILM-MAP.md` | The same as a page. Written by `tools/make_map.py` |
| `CHANGELOG.md` | Every version, newest first |
| `final/` | The current film and its two sound layers |
| `scenes/`, `characters/`, `places/`, `music/` | Approved material only |
| `story/` | Brief, chosen character looks, storyboard sketch, script, budget, spending reports, status files |
| `social/` | Social media pictures, if they were made |
| `tools/` | Scripts to join, change and check the film. Each one explains itself with `--help` |
| `older/` | Replaced files, by version |

Second copy: <where, or "none yet">. If two copies differ, the higher version in `CHANGELOG.md` wins.

## How to make a change

1. Find the shot: film time x frames a second = frame. Look at the film there, and say which shot you mean.
2. Give the cost and wait for a yes. Make a cheap draft first, with the locked references below.
3. Show the draft and wait for a yes. Then make the full quality from the same draft.
4. `python3 tools/patch_film.py FILM NEW_CLIP START_FRAME FRAMES NEW_FILM`, for the film and for the file of its act.
5. `python3 tools/check_change.py NEW_FILM OLD_FILM`: only the shot and a short stretch around it may differ. Look at frames before, inside and after.
6. Move the old files to `older/<version>/`. Delete nothing without a clear yes.
7. Update `film-map.csv` and the version in `film.json`, run `python3 tools/make_map.py . --film final/<film>`, and write the log entry.
8. Report what changed, at what time, and the credits spent and left.

## Movie vibe

<The approved vibe card and its date. Every scene, sound and later change follows it. Only the person can change it.>

| Line | This film |
|---|---|
| Vibe in one sentence | |
| Main feeling, and at most one second one | |
| Look | |
| Voices | |
| Singing | |
| Music | |
| Sounds | |
| Humour | |
| Pace and camera | |
| Never | |
| Line for prompts, copied word for word | |

## Film rules

<For example: nobody looks at the camera. Only these words may appear on screen: ...>

## Locked references

| Character or place | File | Job id | Identity in words | Approved |
|---|---|---|---|---|
