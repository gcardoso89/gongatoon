# The film tools

Python 3.9 or newer and `ffmpeg` with `ffprobe` 5.1 or newer. Nothing else. Run them from the film folder, as `python3 tools/<name>.py`. Every tool explains itself with `--help`. None of them writes over a film or a picture.

| To do this | Run |
|---|---|
| Create a film folder | `python3 <film-rules>/scripts/new_film.py FOLDER "TITLE"` |
| Write the map page and check the map | `make_map.py . --film final/film.mp4` |
| Join the acts, music and sound | `join_film.py . final/film-0.2.mp4` |
| Swap one shot | `patch_film.py FILM NEW_CLIP START_FRAME FRAMES NEW_FILM --from SECOND` |
| See what differs between two versions | `check_change.py NEW_FILM OLD_FILM` |
| Mix the sound again | `remix_sound.py FILM MUSIC NATURAL_SOUNDS NEW_FILM` |
| Cut a picture to social media sizes | `social_pack.py PICTURE social --for youtube x` (`--list` shows all) |
| See both sides of every cut | `cut_sheet.py FILM OUT_FOLDER --map .` |

`<film-rules>` is the folder of this skill.

## film.json

```json
{
  "title": "The Paper Boat",
  "version": "0.2",
  "fps": "24",
  "width": 1920,
  "height": 1080,
  "natural_gain": 0.9,
  "acts": [
    {"n": "1", "name": "The harbour", "file": "scenes/act-1.mp4", "gain_db": 0},
    {"n": "2", "name": "The storm", "file": "scenes/act-2.mp4"}
  ],
  "music": [
    {"file": "music/harbour.mp3", "act": "1", "at": 0, "fade_out": 2},
    {"file": "music/storm.mp3", "act": "2", "at": 1.5, "from": 4, "length": 30, "gain_db": -2}
  ]
}
```

The acts are in playing order. The file of an act has its natural sound and no music. `at` counts from the start of the act, so music follows its act when the order changes. For 23.976 or 29.97 frames a second, write `"24000/1001"` or `"30000/1001"`.

## Things to know

- **Keep the files of the acts up to date.** After swapping a shot in the film, swap it in the file of its act too, with the start frame counted from the start of the act. Otherwise the next join brings the old shot back.
- **After a swap,** `check_change.py` lists the shot plus the stretch up to the nearest key frames, about 2 seconds on each side. That stretch looks the same, but was encoded again. The sound must not appear.
- **After a new join,** use `check_change.py --look`, which compares how the pictures look.
- **A split screen** is one shot with one map row for each part, such as `left half` and `right half` in `part_of_picture`. To change one half, first join both halves into one full picture.
- **A swapped clip is never slowed down or repeated.** If it is too short, the tool stops and says so.
- `.build/` in the film folder holds prepared acts. It can be deleted at any time and must not be copied to a backup.
