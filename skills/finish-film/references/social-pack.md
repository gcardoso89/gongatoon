# The social media pack (optional)

A set of PNG pictures to share the finished film: a YouTube thumbnail, and the same idea in the sizes of other platforms. It belongs to the final full-quality production, after the person has approved the joined film.

## Ask first

Offer it once, in one message. If they say no, finish the film without it.

1. **Which platforms?** Show the list below and let them pick any number. Recommend the YouTube thumbnail if the film goes on YouTube. Make only what they pick.
2. **Which moment and which title?** Suggest one picture and say why. Use the public title, and keep the ending and any surprise out of it.
3. **The cost.** Give it with the question, as in "What it costs", and wait for a yes.

If the question tool allows only a few options, group them: YouTube, Instagram and Facebook, TikTok, others. Then ask which others.

| Name in the tool | For | Size |
|---|---|---|
| `youtube` | YouTube video thumbnail | 3840 x 2160 |
| `youtube-shorts` | YouTube Shorts thumbnail | 2160 x 3840 |
| `instagram-post` | Instagram post | 1080 x 1350 |
| `instagram-story` | Instagram story or Reel cover | 1080 x 1920 |
| `tiktok` | TikTok photo post or video cover | 1080 x 1920 |
| `facebook-post` | Facebook post | 1080 x 1350 |
| `facebook-story` | Facebook story | 1080 x 1920 |
| `x` | X post | 1600 x 900 |
| `linkedin` | LinkedIn post | 1200 x 627 |
| `pinterest` | Pinterest pin | 1000 x 1500 |
| `threads` | Threads post | 1440 x 1800 |
| `bluesky` | Bluesky post | 1080 x 1350 |
| `square` | Square, for anywhere else | 1080 x 1080 |

Sizes are from January 2027. Platforms change them, so check the chosen ones again on the platform's help page. For a new size or another platform, use `--size name=WIDTHxHEIGHT`.

## What it costs

- **Cutting to size is free.** The tool does it on the computer.
- **A frame of the finished film is free**, and big enough for the wide sizes. The exception is `youtube`: it comes out at 1920 x 1080, which YouTube accepts, but is below its recommended size.
- **New pictures cost credits.** At most two are needed: one wide and one tall. The tall one can often be made by extending the wide one upwards and downwards.

The budget gate and the spending report apply. If the pack wasn't in the budget, add it as its own part, and say whether it comes from the reserve or needs a higher limit.

## Make it

1. Choose the wide picture: a few large faces, one clear feeling, readable when it is as small as a stamp. Take a film frame, an approved still, or a new picture made with the locked sheets and the vibe card's line for prompts.
2. For the tall sizes, get a tall picture. Cutting a wide one to 9:16 keeps only a third of it.
3. Ask for pictures **without text**. Use the film's own lettering as a PNG with a see-through background, and let the tool place it on each size. Then it is spelled correctly and never cut off. If the film has no such lettering, leave the title out or make it once.
4. Check every face against its sheet, and get a yes for the one or two pictures before cutting.
5. Cut them, once for each picture:

```
python3 tools/social_pack.py final/film.mp4 social --at 42.5 --for youtube x linkedin --title social/source/title.png
python3 tools/social_pack.py social/source/tall.png social --for instagram-story tiktok --title social/source/title.png --focus 0.5 0.4
```

`--focus` is the point to keep, from `0 0` at the top left to `1 1` at the bottom right. `--title-at top` moves the lettering up.

6. Look at **every** PNG, also at the size of a phone. No face is cut or covered by the title, and nothing important is under the buttons of the app. Act on each line that starts with `look:`. Bluesky takes only about 1 MB for a picture, so it usually needs a JPG copy as well.
7. Show them together and ask for one yes. Keep the approved files in `social/`, with the pictures they came from in `social/source/`, and write a log entry.

A film folder made before this tool existed doesn't have it. Run `new_film.py` on that folder again: it adds missing tools and keeps every file that is there.

## Privacy

Making the pack is not permission to post it. Never upload or publish it unless the person asks for that step. If the film is private or a surprise, say so when you offer the pack. Posting a picture of real people needs their agreement, just like the film.
