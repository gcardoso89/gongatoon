---
name: finish-film
description: Finish an AI-made animated film with original music, sound mix, titles, logo, trailer and an optional social media pack, and join the acts into one film. Use when scoring, mixing, titling, joining, exporting or delivering an animated film, or when making its trailer, its YouTube thumbnail or pictures for social media.
license: MIT
---

# Finish the film

**First load the `film-rules` skill of this plugin** (if you can't load it by name, read `../film-rules/SKILL.md`). Music, voices and pictures cost credits too, so the budget gate and the spending report apply here. Pictures and scenes for titles and trailers follow the `design-cast` and `direct-scenes` skills. The commands of the tools are in the tools page of `film-rules`.

## Music and sound

- Claude cannot hear. Measure levels and timing, say that it was not checked by ear, and ask the person to listen.
- Take instruments, mood, voices and singing from the vibe card, for every piece, the titles and the trailer.
- Build the music from the story: a theme for each main character that joins when they do. Give each part its own piece. One long score is hard to fit when acts move.
- Describe the emotional curve with times: upbeat, slowing, quiet, rising, resolving. Offer two versions.
- Move between moods gradually. Let endings come down in pitch and volume before the next act. This can often be done in the mix at no cost.
- Keep music, natural sound and narration as separate files to the end.
- Sound generated with video can contain hiss, metallic treble, voices or its own quiet music. Test it in the pilot. If it is harsh, choose recorded or library sounds early. Late filtering and effects synthesised from nothing rarely save it.

## Titles, logo and trailer

- Design the logo as a picture first: several directions, then variations of the favourite, tied to the story's symbols. Animate only the chosen one. Letters animated with code tend to look stiff next to a designed logo.
- Make one animation without a tagline, so film, sequel and trailer can share it. Reuse its lettering for "the end", "coming soon" and thumbnails.
- For a trailer, get the script and narrator lines approved before making pictures. Confirm who speaks. Take its drama from a character's personality, and let it recover with a joke.

## Joining and delivery

- Fix the format on day one: 1920 x 1080, 24 frames a second, 48 kHz sound, unless the film needs another.
- Each act arrives with natural sound only, its music separately, and its exact number of frames.
- Join with `join_film.py`, which reads the order, music and levels from `film.json`. It keeps each prepared act, so one changed act can be replaced without preparing the rest again. Then compare the new film with the old one with `check_change.py`.
- Watch the first full version early. Sudden cuts, missing scenes and weak faces show up only in the whole film.
- Deliver one version of the film alone and one with extras. Keep file names stable, so links still work.
- Finish by updating the folder: map, log, `AGENTS.md` and version, as in the film folder page of `film-rules`.
- If the film is a surprise, remind the person to upload it as private or unlisted.

## Social media pack (optional)

The last sub-step of the full-quality production. When the person has approved the joined film in full quality, offer it once: a YouTube thumbnail and PNG pictures in the sizes of other platforms. **Ask which platforms they want**, make only those, and skip the step if they say no. Give the cost first. Read [the social media pack](references/social-pack.md) before you offer or make one, also when they ask only for a thumbnail.
