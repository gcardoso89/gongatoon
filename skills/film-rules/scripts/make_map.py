#!/usr/bin/env python3
"""Write FILM-MAP.md from film-map.csv and film.json, and check that the map is right.

usage: make_map.py [FILM_FOLDER] [--film final/film.mp4]

Checks: every act is known, shots follow each other without holes or overlaps, every clip
exists, and with --film also that the film has as many frames as the map.
It writes the page also when a check fails, lists the problems, and ends with an error."""
import argparse
import os
import sys

from filmlib import clock, film_folder, need, need_ffmpeg, packets, read_film, read_map

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('folder', nargs='?', default='.')
a.add_argument('--film', help='the finished film, to compare its length with the map')
o = a.parse_args()
root = film_folder(o.folder)
film, rows = read_film(root), read_map(root)
fps, acts = film['fps'], film['acts']
problems = []
known = [str(x['n']) for x in acts]

for r in rows:
    if r['act'] not in known:
        problems.append(f"shot {r['shot']}: act {r['act']} is not in film.json")
    if r['frames'] < 1:
        problems.append(f"shot {r['shot']}: has no frames")
    if not r['clip']:
        problems.append(f"shot {r['shot']}: no clip")
    elif not os.path.exists(os.path.join(root, r['clip'])):
        problems.append(f"shot {r['shot']}: {r['clip']} is missing")
for x in acts:
    if not os.path.exists(os.path.join(root, x['file'])):
        problems.append(f"act {x['n']}: {x['file']} is missing")
    if str(x['n']) not in [r['act'] for r in rows]:
        problems.append(f"act {x['n']}: no shots in the map")

# Rows of one shot (for example the two halves of a split screen) share act, shot and start.
shots, end = [], 0
for r in rows:
    if shots and (r['act'], r['shot']) == (shots[-1]['act'], shots[-1]['shot']):
        if (r['start_frame'], r['frames']) != (shots[-1]['start_frame'], shots[-1]['frames']):
            problems.append(f"shot {r['shot']}: its rows have different frames")
        continue
    if r['start_frame'] != end:
        problems.append(f"shot {r['shot']}: starts at {r['start_frame']}, but the shot before ends at {end}")
    end = r['start_frame'] + r['frames']
    shots.append(r)
order = [r['act'] for i, r in enumerate(shots) if not i or shots[i - 1]['act'] != r['act']]
if [n for n in known if n in order] != order:
    problems.append('the acts in the map are not in the order of film.json')
if o.film:
    need_ffmpeg()
    path = o.film if os.path.exists(o.film) else os.path.join(root, o.film)
    need(path)
    n = len(packets(path))
    if n != end:
        problems.append(f'the film has {n} frames, the map {end}')


def cell(x):
    return str(x or '').replace('|', '\\|').replace('\n', ' ')


out = [f"# Film map: {film['title']}, version {film['version']}", '',
       'Written from `film-map.csv` and `film.json` by `tools/make_map.py`. Change those, not this page.', '',
       f'- {float(fps):g} frames a second, {film["width"]} x {film["height"]}. The first frame is 0.',
       f'- Length: {clock(end, fps)}, {end} frames.', '',
       '## Acts', '', '| Act | Name | Starts | Start frame | Frames | File |', '|---|---|---|---|---|---|']
for x in acts:
    mine = [r for r in shots if r['act'] == str(x['n'])]
    if mine:
        s = mine[0]['start_frame']
        out.append(f"| {x['n']} | {cell(x['name'])} | {clock(s, fps)} | {s} | {sum(r['frames'] for r in mine)} | `{x['file']}` |")
if film.get('music'):
    out += ['', '## Music', '', '| Piece | Act | Seconds after the act starts |', '|---|---|---|']
    out += [f"| `{m['file']}` | {m['act']} | {m.get('at', 0)} |" for m in film['music']]
for x in acts:
    out += ['', f"## Act {x['n']}: {x['name']}", '',
            '| Shot | Time | Start frame | Frames | What happens | Clip | From second | Job id | Changed in | Note |',
            '|---|---|---|---|---|---|---|---|---|---|']
    last = None
    for r in (r for r in rows if r['act'] == str(x['n'])):
        lead = [r['shot'], clock(r['start_frame'], fps), r['start_frame'], r['frames'], r['what_happens']]
        part = '' if r['part_of_picture'] in ('', 'full') else f"{r['part_of_picture']}: "
        out.append('| ' + ' | '.join(map(cell, (lead if r['shot'] != last else [''] * 5) + [
            f"{part}`{r['clip']}`", r['clip_starts_at_seconds'], r['job_id'], r['changed_in'], r['note']])) + ' |')
        last = r['shot']
with open(os.path.join(root, 'FILM-MAP.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print(f'FILM-MAP.md: {len(shots)} shots, {end} frames')
for p in problems:
    print('PROBLEM:', p)
sys.exit(1 if problems else 0)
