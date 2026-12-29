#!/usr/bin/env python3
"""Create the folder of a new film: documents, sub-folders and tools.

usage: new_film.py FOLDER "TITLE" [--fps 24] [--size 1920x1080]

It never replaces a file that is already there."""
import argparse
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(HERE, '..', 'templates')
FOLDERS = ['final', 'scenes', 'characters', 'places', 'music', 'story', 'tools', 'older']

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('folder')
a.add_argument('title')
a.add_argument('--fps', default='24')
a.add_argument('--size', default='1920x1080')
o = a.parse_args()
try:
    width, height = map(int, o.size.lower().split('x'))
except ValueError:
    a.error('--size looks like 1920x1080')

for f in FOLDERS:
    os.makedirs(os.path.join(o.folder, f), exist_ok=True)
made = []


def write(name, text):
    path = os.path.join(o.folder, name)
    if os.path.exists(path):
        print(f'kept {name}, it was there already')
        return
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    made.append(name)


for name in ('AGENTS.md', 'CHANGELOG.md', 'film-map.csv'):
    with open(os.path.join(TEMPLATES, name), encoding='utf-8') as f:
        write(name, f.read().replace('{{TITLE}}', o.title))
write('film.json', json.dumps({
    'title': o.title, 'version': '0.1', 'fps': o.fps, 'width': width, 'height': height,
    'natural_gain': 0.9, 'acts': [], 'music': []}, indent=2, ensure_ascii=False) + '\n')
for name in sorted(os.listdir(HERE)):
    if name.endswith('.py') and name != 'new_film.py':
        to = os.path.join(o.folder, 'tools', name)
        if not os.path.exists(to):
            shutil.copyfile(os.path.join(HERE, name), to)
            made.append('tools/' + name)
print(f'{o.folder}: made {", ".join(made) or "nothing new"}')
