# The film folder

Create it on day one with `new_film.py` (see [tools](tools.md)).

| Path | Contents |
|---|---|
| `AGENTS.md` | Start here: what the film is, where things are, the movie vibe, the film rules, locked references, how to make a change |
| `film.json` | Format, version, order of the acts, music and sound levels. The tools read it |
| `film-map.csv` | Every shot with its frames and exact file. **Edit this one** |
| `FILM-MAP.md` | The same as a page to read, written by `make_map.py` |
| `CHANGELOG.md` | Every version, newest first |
| `final/` | The current film, plus its music and its natural sounds as separate full-length files |
| `scenes/` | The approved clips and the finished video of each act |
| `characters/`, `places/` | Approved sheets and place pictures only |
| `music/` | The pieces used, with clear names |
| `story/` | Brief, chosen character looks in `looks/`, storyboard sketch if there is one, script, plan, budget, spending reports and status files |
| `social/` | The social media pack, if there is one. The pictures it was cut from are in `social/source/` |
| `tools/` | The scripts needed to join, change and check the film |
| `older/` | Replaced files, by version number |

**Naming.** Name scenes by what happens, such as `harbour-reunion`, not only by number, because act orders change. If the order changes, update `film.json` and the map at once. Rename files from the video tool to clear names when they are approved, and keep their job id in the map.

**Film map.** One row for each shot: act, shot number, start frame, number of frames, what happens, clip file, second where it starts in that clip, job id, the version that last changed it, and notes such as "edited after generation". Fill it in when each act is approved, while the ids are known. Rebuilding it afterwards is slow, and some ids can't be found again.

**Change log.** Works like a history of commits. Drafts before the first complete film are 0.1, 0.2 and so on. The first film the person approves as finished is 1.0. A small change is 1.1, 1.2. A new cut that moves later scenes is 2.0. Each entry has: date, the person's words, shot and time, old file, new file, credits, checks made, and approval.

**AGENTS.md.** Short and complete, for a reader who has seen nothing else. Include privacy, for example that the film is a surprise. Say what must never change, and which version wins if two copies differ. Update it when a rule changes.

## Status files

While the film is being made, keep one short status file for each act and one for the film in `story/`:

- What is approved, in the person's words and with the date
- Which details are true, and which are inventions
- The job ids to use, and the ids that are rejected
- What has been sent, so nothing is paid for twice
- Credits used out of the limit, and in the film's file the budget by part: allocated, spent, left, and which planned work is done or still to do
- What is waiting, and for whom
- The current film order, with old and new act numbers if they changed

If several chats work at once, one owns the full film and the join. All use the same rules list and locked references. A new rule goes to every chat straight away.

## Keep it in sync

After every change, update the final film, the clips, the map, the log and `AGENTS.md` in the same step. Then run `make_map.py`, which also checks that every file named in the map exists. If there is a second copy, update it too, or tell the person exactly which files to copy.

- Only approved work goes in the main folders. Drafts and rejected tries stay in the video tool or in a work folder.
- When something is replaced, move the old file to `older/<version>/`. Don't delete it yet.
- When the person has watched the new film and is happy, list what is in `older/`, with its size, and ask to delete it. Delete only after a clear yes. The log keeps the entry, but says that the file is gone and can't be brought back.
- Never delete a file that the person added, unless they ask for it.
- Watch the storage limit of the place where the folder is.
