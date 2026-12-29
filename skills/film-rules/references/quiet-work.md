# Quiet work with Higgsfield

The person wants to see the film, not the machinery. A plugin can't switch off the app's own display of tool calls. It can make far fewer of them, avoid the ones that open a panel, and stay silent in between. Tool names are from December 2026: if one is missing, look for the tool that does the same.

## Which calls to use

| Do this | Instead of | Because |
|---|---|---|
| `generate_image_batch`, `generate_video_batch`, `generate_audio_batch`, also for one item | `generate_image`, `generate_video`, `generate_audio` | The single tools open a panel each time |
| `jobs_wait`, up to 12 jobs in one call | Checking each job | It opens no panel |
| `estimate_image_cost` and the other estimates, `balance` | Opening the price page | They open no panel |
| One `show_generation_by_ids` for the finished set, only if you can't show the pictures yourself | `job_display` for each one, `show_generations` | One panel for each decision, not one for each job |

The batch tools may ask you to open the Studio panel with `show_generations` first. They let you skip that when the person wants the panel closed. Treat that as their wish with this plugin, unless they ask to watch. If a call reports a real problem, such as too few credits, or asks for a choice about payment, do bring that to the person.

Check all prompts first, then send a whole step together, within the agreed budget. Leave some seconds between checks on long jobs.

## What to tell the person

Write a message only for:

- a decision or approval that is theirs, with one clear question
- a finished result, shown once and together, with the spending report
- a problem that changes cost, time or the film
- the start of a step that takes long: one line with what is being made, the cost and roughly how long

Don't write about job ids, waiting, model settings, uploads, retries that worked or which tool you call next. Keep ids in the status files. Money is never hidden: failed tries and redos still appear in the spending report.

## What the person can switch off

Tell them once, when Higgsfield is first used, and only the lines for the app they use:

- **Claude on the web or the desktop app:** in **Customize > Connectors > Higgsfield**, under **Tool permissions > Interactive tools**, set the panels they don't want to **Blocked**, such as `show_generations` and `job_display`. A blocked tool can't be used at all, so keep `show_generation_by_ids` if they want to see results in the chat. On a phone, the same choice is in the connector's list of tools.
- **Fewer approval questions:** in the same place, set tools that cost nothing, such as `balance`, `jobs_wait` and the estimates, to **Always allow**. Suggest leaving the tools that spend credits on **Needs approval**.
- **Claude Code in the desktop app:** choose **Transcript view > Normal** in the session's menu. Tool calls are then folded into summaries.
- **Claude Code in the terminal:** `/focus` shows only the last prompt, a one-line summary of the tool calls and the final answer. It needs the full-screen display.

A small line for each tool call, or a group of them, can stay visible. Say so honestly if they ask to hide everything.
