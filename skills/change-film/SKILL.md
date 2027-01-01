---
name: change-film
description: Change one detail in a finished or half-finished AI-made film without touching the rest, by finding the shot, drafting it, swapping it in, checking frame by frame, logging the version and undoing changes. Use when a folder holds a film with AGENTS.md, a film map or a change log, or when someone wants to fix one shot, the sound or a mistake in a film.
license: MIT
---

# Change a film

**First load the `film-rules` skill of this plugin** (if you can't load it by name, read `../film-rules/SKILL.md`), and read its tools page.

Then read the film's `AGENTS.md`, `FILM-MAP.md` and the top entry of `CHANGELOG.md`. Say in one line which version it is. Don't interview the person again. The rest of the film is approved and must stay exactly as it is.

If there is no map, offer to make the map, the log and `AGENTS.md` first. A shot can still be swapped without them: find its first and last frame in the film itself.

## Steps

1. **Find the shot.** Turn the time they give into a frame, find it in the map, look at the film there, and say which shot you mean. If they describe a scene, search the map's descriptions.
2. **Give the cost** and wait for a yes. Trimming, sound levels and going back to an older clip are usually free.
3. **Draft only that shot,** with the locked references and the neighbouring shots as the match. All four gates apply, the shot follows the vibe card in `AGENTS.md`, and the `direct-scenes` skill has the method and the checks.
4. **Show it, wait for a yes, then make the full quality** from the same draft.
5. **Put it in** with `patch_film.py`, at the same start frame and with the same length, in every version of the film. Do the same in the file of its act, so that a later join keeps the change. The rest of the film and its sound stay as they are.
6. **Compare the new film with the old one** with `check_change.py`. Only the changed shot may differ, plus a short stretch around it if it had to be encoded again. Check the total number of frames, and look at frames before, inside and after.
7. **Sync the folder.** Move the old clip to `older/<version>/`, edit the row in `film-map.csv`, set the new version in `film.json`, run `make_map.py`, and write the log entry. Then report: what changed, where in the film, and the credits spent. If `social/` holds a picture of something that changed, say so and offer to make it again.

A shot that gets longer or shorter moves everything after it, music included. First try to take the time from a neighbouring shot. If that isn't possible, say that it is a new cut, and give its cost and risk first.

To undo a change, put the old clip back from `older/` and write that as a new entry.

## Changing only the sound

The film's sound is two full-length layers in `final/`: the music and the natural sounds. Edit only one of them, mix them with `remix_sound.py`, and check that only the sound changed. The picture is copied, not encoded again.
