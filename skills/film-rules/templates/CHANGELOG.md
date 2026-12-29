# Change log: {{TITLE}}

Every change to the film gets a number and an entry here, newest first, like a git history. Nothing in the film changes without an entry.

- 0.1, 0.2 and so on: drafts before the first complete film.
- 1.0: the first film that was approved as finished.
- 1.1, 1.2 and so on: small changes. Nothing else in the film moves.
- 2.0: a new cut, in which later scenes move.

**Going back:** put the old clip back from `older/` at the same start frame, and write that as a new entry.

## Template

```
## <version>, <date>
- Asked: "<the person's words>"
- Shot: <act and shot>, film time <m:ss>, frames <first> to <last>
- What changed: <one or two sentences>
- Old clip: <path>, job id <id>, kept in older/<version>/
- New clip: <path>, job id <id>, starts at second <n>
- Sound: <not changed, or what changed>
- Credits: <spent>, balance after <n>
- Checked: <number of frames, result of check_change.py, frames looked at>
- Approved: <their words and the date, or "waiting">
```
