<p align="center"><img src="assets/gongatoon-logo.png" alt="Gongatoon" width="600"></p>

# Gongatoon

Skills that help Claude make an animated short film with you, from the first idea to the finished video, and change it later without breaking the rest.

You tell the story and approve each step. Claude works as writer, director and producer, and uses the AI image, video and music tools you connect.

## What it does differently

- **Budget first.** You get a budget before anything is made, and a spending report after every step that costs credits. It shows what each part of the film was given, what it has used, what is left and which planned work is still to do.
- **One movie vibe.** Sweet, crazy, funny or a fairy-tale musical, with or without talking and singing. You choose it once, and every scene, song and later change follows it.
- **Choose the characters first, build them later.** You pick one simple look for each main character. The detailed character sheets are made only when the story works, so you don't pay for a character that gets cut.
- **A quick storyboard sketch, if you want it.** A few rough, very cheap pictures of the key scenes with the characters you chose, only to test the flow of the story.
- **Quiet work.** Claude uses the Higgsfield calls that open no panel where it can, and writes only for decisions, results and problems. A plugin can't hide every tool call, but [some settings help](skills/film-rules/references/quiet-work.md#what-the-person-can-switch-off).
- **Scenes that make sense.** Every scene gets a map of the room and a camera plan, so the chalkboard isn't behind the students and nobody walks away from the train they want to catch.
- **One story, not a slide show.** Scenes are directed as continuous videos, and every cut is planned and checked.
- **Draft cheap, then finish.** You approve a low-cost draft before the full quality is made.
- **A social media pack, if you want it.** At the end, choose your platforms and get a YouTube thumbnail and PNG pictures in the right sizes for Instagram, TikTok, Facebook, X and others.
- **Safe changes.** Each film has a map of its shots and a change log, a bit like git. Swapping one shot leaves every other part of the film as it was.

## The skills

| Skill | Use it to |
|---|---|
| `plan-film` | Tell the story, choose key moments, symbols and the movie vibe, sketch a storyboard, write the script, plan the budget |
| `design-cast` | Choose a simple look for each main character, then, after the storyboard sketch, build and lock the characters and places |
| `direct-scenes` | Make and check the scenes |
| `finish-film` | Add music, sound, titles and a trailer, join the film, and make an optional social media pack |
| `change-film` | Change one detail in an existing film |
| `film-rules` | The shared rules. The other skills load it by themselves |

## Install

**Claude on the web or in the desktop app:** open **Customize > Plugins**, select **Add > Add marketplace**, enter `gcardoso89/gongatoon`, and add the plugin.

**Claude Code:**

```
/plugin marketplace add gcardoso89/gongatoon
/plugin install gongatoon@gongatoon
```

**From a ZIP:** download this repository as a ZIP, then use **Customize > Plugins > Add > Upload plugin**.

**Formerly Animated Movie Maker.** If you have the old one, remove its marketplace `animated-movie-maker` first, which also uninstalls the plugin. Then add the new marketplace and install again, as above. In Claude Code, remove the old one with:

```
/plugin marketplace remove animated-movie-maker
```

Then say, for example: *"I want to make a two-minute animated film about the baker on my street."*

## What you need

- **An AI image and video tool** connected to Claude. The method was developed with [Higgsfield](https://higgsfield.ai), and its rules are not tied to one tool. These tools charge for what you make. A film can cost a lot of credits, so agree on a limit.
- **Python 3.9+ and [ffmpeg](https://ffmpeg.org) 5.1+** for joining and changing films and cutting pictures to size. The tools use nothing else.
- **A folder** for the film, ideally on your own computer.

Prices and model names in the skills are from December 2026 and marked as such. Claude is told to check them again.

## The film tools

Eight small Python scripts in [`skills/film-rules/scripts`](skills/film-rules/scripts). They also work without Claude. See [how to use them](skills/film-rules/references/tools.md).

## Good to know

- Claude can't hear. It measures sound, and you have to listen.
- AI video still makes mistakes. The checks find many of them, not all.
- If your film shows real people, ask them, and check what your video tool does with uploaded photos. The skills treat every film as private until you say otherwise.

## Contributing

Problems and ideas are welcome as issues. Rules that apply to the whole film belong in `film-rules`, written once. Please use made-up examples, never details of a real film or person. Run the tests with:

```
python3 -m unittest discover tests
```

## Licence

[MIT](LICENSE). This is an independent project, not made or endorsed by Anthropic or Higgsfield.
