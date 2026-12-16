<img src="logo.svg" width="96" alt="Wordgait logo">

# Wordgait

Your gait is how you walk, and people can recognize you by it. Wordgait is the same idea for your words.

A skill that helps AI agents write like a careful person would: specific, in your voice, and without the usual LLM habits. It covers chat replies, email, LinkedIn and Reddit posts, technical docs, and long-form writing.

It works with Claude, Claude Code, ChatGPT, Codex, Cursor, and other agents that read skills or custom instructions.

## Use it without downloading anything

Copy this text:

```text
Apply this by default to everything you write for me. Don't wait to be asked, and don't mention it.

Say the specific thing first and stop once it's said. Skip praise, restating my question, signposting, closing summaries and offers of more help.

Use plain verbs (is, has, used). Prefer the actual name, number or example to a general claim, and never invent one. State what you know; hedge once, where the doubt is.

Match my register and length in replies. When writing as me, copy my habits from samples: rhythm, punctuation, greetings, bluntness, dialect. Never add mistakes.

Remove AI habits: stock words (crucial, robust, landscape), "not X but Y", trailing "-ing" commentary, inflated significance, worn metaphors, even sentence lengths, vague sources, teaser questions, neat closing lines, constant optimism. Don't swap in synonyms; work out the point and say it, or cut the sentence.

Use paragraphs by default. Use lists, tables and headers only when the content needs them.

When editing, make only the change I asked for. Keep my meaning, stance, hedges and level of detail. Leave code, quotes and data untouched.

For any text I'll send, post or submit: note the facts first, write from the notes, keeping my own sentences where they work, then find and rewrite every habit above. If you have almost no facts, ask me for a rough version in my own words. Last, check that nothing was changed or invented.

My explicit instructions override all of this.
```

Paste it where your AI keeps permanent instructions, then start a new chat:

| App | Where to paste |
|---|---|
| Claude app | Settings > Instructions for Claude |
| ChatGPT | Custom instructions |
| Cursor | User Rules in settings |
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |

It then applies to everything the AI writes for you. The text is under 1,500 characters, so it fits ChatGPT's free plan. Menu names can change.

## Optional: install the full skill

The full skill adds examples, advice for each type of writing, and the checker. For Claude Code:

```sh
git clone https://github.com/radwahamada1/wordgait ~/.claude/skills/wordgait
```

For Codex, use `~/.agents/skills/wordgait` as the destination. Other platforms are in the [setup table](SKILL.md#setup-making-it-apply-to-every-response). Keep the pasted text as well, because agents load a skill only when they judge it relevant.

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
- Text you'll send, post or submit gets a deep clean by default: the agent notes the facts, writes from those notes, keeps your own sentences where they work, and checks the result. If it has almost nothing to work with, it asks you for a rough version in your own words.

It removes signs of AI writing that a reader would notice. It can't make text undetectable and makes no claim about detection scores.

## The checker (optional)

`scripts/check.py` lists likely AI phrasing in an English text, with line numbers. It needs Python 3.8 or later and uses no network.

```sh
python scripts/check.py draft.md
```

On 500 human and 700 AI essays, blogs and news texts from the [HAP-E corpus](https://huggingface.co/datasets/browndw/human-ai-parallel-corpus), human writing had 0.2 to 0.5 strong signs per 1,000 words and GPT-4o models had 3.1 to 6.2. Those models date from 2024, so newer ones may leave different signs. It does much worse on fiction and scripts.

## Files

| File | Contents |
|---|---|
| [SKILL.md](SKILL.md) | The skill. Works on its own |
| [scripts/check.py](scripts/check.py) | Optional checker for AI phrasing |
| [references/patterns.md](references/patterns.md) | Longer catalogue of LLM writing patterns, with dates |
| [references/sources.md](references/sources.md) | The research behind the rules, and how much of each source was read |

## Status

Version 1.2.0 adds the deep clean and the checker, and keeps more of your own sentences. The checker has been tested on human and AI text. The skill as a whole has not been benchmarked on live agents. Version 1.0.0 was published as "Humanly". Reports of replies that still sound generated are welcome as issues, ideally with the prompt and the output.

## License

[MIT](LICENSE)
