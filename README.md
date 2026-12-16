<img src="logo.svg" width="96" alt="Wordgait logo">

# Wordgait

Your gait is how you walk, and people can recognize you by it. Wordgait is the same idea for your words.

A skill that helps AI agents write like a careful person would: specific, in your voice, and without the usual LLM habits. It covers chat replies, email, LinkedIn and Reddit posts, technical docs, and long-form writing.

It works with Claude, Claude Code, ChatGPT, Codex, Cursor, and other agents that read skills or custom instructions.

## What changes

Facts given: ran first half marathon yesterday, finished in 2:41, nearly quit in week three of training, happy with the result.

Without it:

> Yesterday, I crossed more than a finish line. 🏃 Running my first half marathon wasn't just about the miles — it was about resilience, discipline, and growth. Here's what it taught me about leadership:

With it:

> Ran my first half marathon yesterday in 2:41. I nearly quit in week three of training, so I'm happy with that.

This pair was written by hand to show the aim. There are more in [SKILL.md](SKILL.md#examples).

## How it works

- It asks the agent to work out what a weak sentence was trying to say, then write that. Swapping "delve" for "explore" fixes nothing.
- It follows your habits from samples or your own messages, and leaves dialect alone.
- It never invents anecdotes, numbers or quotes to sound human.
- When editing, it keeps your meaning, stance and hedges.
- Each draft gets a silent check for facts first, then for repeated patterns.

It isn't a detector-evasion tool and makes no claim about AI detection scores.

## Install

For Claude Code, clone it into your personal skills folder:

```sh
git clone https://github.com/radwahamada1/wordgait ~/.claude/skills/wordgait
```

For Codex, use `~/.agents/skills/wordgait` as the destination. For the Claude apps, zip the `wordgait` folder and upload it as a skill. Other platforms are covered in the [setup table](SKILL.md#setup-making-it-apply-to-every-response).

### Make it apply to every reply

Agents load a skill only when they judge it relevant. To have the rules active all the time, paste the compact version from the [setup section](SKILL.md#setup-making-it-apply-to-every-response) into your `CLAUDE.md`, `AGENTS.md`, or custom instructions. It is under 1,500 characters.

## Files

| File | Contents |
|---|---|
| [SKILL.md](SKILL.md) | The skill. Works on its own |
| [references/patterns.md](references/patterns.md) | Longer catalogue of LLM writing patterns, with dates |
| [references/sources.md](references/sources.md) | The research behind the rules, and how much of each source was read |

## Status

Version 1.1.0. Version 1.0.0 was published as "Humanly"; only the name and logo changed. The format and size limits have been checked, but the skill has not been benchmarked on live agents. Reports of replies that still sound generated are welcome as issues, ideally with the prompt and the output.

## License

[MIT](LICENSE)
