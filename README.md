<p align="center"><img src="logo.svg" width="96" alt="Wordgait logo"></p>

<h1 align="center">Wordgait</h1>

<p align="center"><b>Makes AI write like you.</b><br>
Your gait is how you walk, and people can recognize you by it. This is the same idea for your words.</p>

<p align="center">
<a href="#play-spot-the-ai-habit">Play</a> &middot;
<a href="#see-it-on-your-kind-of-writing">Examples</a> &middot;
<a href="#use-it-without-downloading-anything">Set up</a> &middot;
<a href="#how-it-works">How it works</a> &middot;
<a href="#the-checker-optional">Checker</a> &middot;
<a href="#questions">Questions</a>
</p>

<p align="center"><a href="demo/wordgait.mp4"><img src="docs/preview.gif" width="480" alt="Wordgait crosses out four empty sentences in an AI email, then writes a new one from the facts the user gave"></a><br>
<sub><a href="demo/wordgait.mp4">Watch the full video, 46 seconds with sound.</a></sub></p>

Wordgait is a free skill for Claude, Claude Code, ChatGPT, Codex, Cursor and other AI agents that read skills or custom instructions. You paste one short text into your AI's settings, and it covers everything the AI writes for you after that.

## Play: spot the AI habit

What's wrong with each of these sentences? Decide first, then click to check.

<details>
<summary><b>1.</b> "I hope this email finds you well."</summary>
<br>

**An empty greeting.** It could open any email to anyone. Wordgait starts with the news, unless you really do write that way.

</details>

<details>
<summary><b>2.</b> "Running my first half marathon wasn't just about the miles — it was about resilience, discipline, and growth."</summary>
<br>

**Two habits.** The first is a staged contrast, "not just X, it was Y". The second is three abstract nouns in a row that nobody asked for. The finishing time, 2:41, is missing.

</details>

<details>
<summary><b>3.</b> "We will be experiencing a slight delay."</summary>
<br>

**The fact is missing.** Until when? The real message was that delivery moved from 3 March to 17 March.

</details>

<details>
<summary><b>4.</b> "Here's what it taught me about leadership:"</summary>
<br>

**A teaser.** It makes you wait for a lesson the runner never mentioned.

</details>

<details>
<summary><b>5.</b> "The migration has three stages: export, transform and load."</summary>
<br>

**Nothing. This one was a trick.** It lists three things because there are three. Wordgait leaves sentences like this alone.

</details>

The longer list is in [references/patterns.md](references/patterns.md).

## See it on your kind of writing

Open the one you write most. These pairs were written by hand to show the aim.

<details open>
<summary><b>Email</b></summary>
<br>

You say: *email dana. delivery moved from 3 march to 17 march, supplier sent the wrong parts. install still takes 2 days*

| Without Wordgait | With Wordgait |
|---|---|
| I hope this email finds you well. I wanted to reach out to provide an important update regarding our project timeline. Unfortunately, due to unforeseen supply chain challenges, we will be experiencing a slight delay. Rest assured, our team remains fully committed to delivering exceptional results. | Hi Dana,<br><br>Delivery has moved from 3 March to 17 March. Our supplier sent the wrong parts. Installation will still take two days once everything arrives.<br><br>Sorry about this. Does the 17th cause problems at your end? |

</details>

<details>
<summary><b>LinkedIn</b></summary>
<br>

You say: *ran my first half marathon yesterday, 2:41. nearly quit in week 3 of training. happy with it*

| Without Wordgait | With Wordgait |
|---|---|
| Yesterday, I crossed more than a finish line. 🏃 Running my first half marathon wasn't just about the miles — it was about resilience, discipline, and growth. Here's what it taught me about leadership: | Ran my first half marathon yesterday in 2:41. I nearly quit in week three of training, so I'm happy with that. |

</details>

<details>
<summary><b>Chat</b></summary>
<br>

You say: *is it ok to leave rice out overnight*

| Without Wordgait | With Wordgait |
|---|---|
| Great question! Leaving rice out overnight is generally not recommended. Cooked rice can contain Bacillus cereus, a bacterium that can produce toxins when left at room temperature. Here are some key tips: **Refrigerate promptly**, **Store properly**, and **Reheat thoroughly**. When in doubt, throw it out! | No, bin it. Cooked rice can carry a bacterium (Bacillus cereus) that makes toxins at room temperature, and reheating won't reliably destroy them. Next time get it in the fridge soon after cooking. |

</details>

<details>
<summary><b>A post with no facts in it yet</b></summary>
<br>

The draft says: *Learning Python has been a transformative journey. It's not just about writing code, it's about solving problems. I'm excited to see where this path takes me!*

There is nothing here to rewrite, so Wordgait asks: "When did you start, what have you built, and what was hard?"

You answer: *since september. script that renames my invoices. regex took me a week.*

> I started learning Python in September. So far I have one useful thing to show for it, a script that renames my invoices, and a week of that went on regex.

</details>

## Use it without downloading anything

**1. Copy this text.** The copy button is in its top right corner.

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

**2. Paste it into your app.** Click yours:

<details>
<summary><b>Claude app</b></summary>
<br>

Settings > Instructions for Claude

</details>

<details>
<summary><b>ChatGPT</b></summary>
<br>

Custom instructions. The text is under 1,500 characters, so it fits the free plan. If you use projects, paste it into the project's instructions too, because those replace the global ones.

</details>

<details>
<summary><b>Cursor</b></summary>
<br>

User Rules in settings

</details>

<details>
<summary><b>Claude Code</b></summary>
<br>

Add it to `~/.claude/CLAUDE.md`

</details>

<details>
<summary><b>Codex</b></summary>
<br>

Add it to `~/.codex/AGENTS.md`

</details>

Menu names can change.

**3. Start a new chat and try it.** Send this, or something you really need to write:

```text
tell my manager im sick today, back thursday, sara has the report
```

<details>
<summary><b>Optional: install the full skill</b></summary>
<br>

The full skill adds examples, advice for each type of writing, and the checker. For Claude Code:

```sh
git clone https://github.com/radwahamada1/wordgait ~/.claude/skills/wordgait
```

For Codex, use `~/.agents/skills/wordgait` as the destination. Other platforms are in the [setup table](SKILL.md#setup-making-it-apply-to-every-response). Keep the pasted text as well, because agents load a skill only when they judge it relevant.

</details>

## How it works

```mermaid
flowchart TD
    A[You ask for a text] --> B[Note the facts you gave]
    B --> C{Enough to write from?}
    C -- No --> D[Ask you for a rough version]
    D --> B
    C -- Yes --> E[Write from the notes,<br>keeping your own sentences]
    E --> F{Any AI habits left?}
    F -- Yes --> G[Work out the point<br>and say it again]
    G --> F
    F -- No --> H[Check every fact again]
    H --> I[You get the text]
```

That is the route for anything you'll send, post or submit. Ordinary chat replies get a lighter check.

- It works out what a weak sentence was trying to say, then writes that. Swapping "delve" for "explore" fixes nothing.
- It follows your habits from samples or your own messages, and leaves dialect alone.
- It never invents anecdotes, numbers or quotes to sound human, and never adds mistakes.
- When you ask for an edit, it keeps your meaning, stance and hedges.

## The checker (optional)

`scripts/check.py` lists likely AI phrasing in an English text, with line numbers. It needs Python 3.8 or later and uses no network. This is what it says about the LinkedIn post above:

```console
$ python scripts/check.py before.md
line 1    !! staged contrast: wasn't just about the miles — it was

1 strong (!!) and 0 weak (.) signs in 32 words.

$ python scripts/check.py after.md
0 strong (!!) and 0 weak (.) signs in 20 words.
```

It missed other habits in the first post, such as the teaser at the end. Treat the result as a list of places to look.

<details>
<summary><b>How it did on 1,200 texts</b></summary>
<br>

On 500 human and 700 AI essays, blogs and news texts from the [HAP-E corpus](https://huggingface.co/datasets/browndw/human-ai-parallel-corpus), human writing had 0.2 to 0.5 strong signs per 1,000 words and GPT-4o models had 3.1 to 6.2. Those models date from 2024, so newer ones may leave different signs. It does much worse on fiction and scripts.

</details>

## Questions

<details>
<summary><b>Will it get my text past an AI detector?</b></summary>
<br>

Don't count on it. Wordgait removes signs that a reader would notice. It can't make text undetectable and makes no claim about detection scores. In a small test, the same two rewritten AI drafts scored 100% on ZeroGPT and 3% and 18% on Desklib. All the numbers are in [references/sources.md](references/sources.md#detector-tests).

</details>

<details>
<summary><b>How does it learn my style?</b></summary>
<br>

It reads what you've already written in the chat, and any samples you give it. Samples of the same kind of writing work best, such as a few old emails when you want an email. You can also add a line to the pasted text with a real habit of yours, like "I sign off with just my initial".

</details>

<details>
<summary><b>Will it change text I wrote myself?</b></summary>
<br>

It makes the edit you ask for and no more. If you ask for a grammar fix, you get a grammar fix.

</details>

<details>
<summary><b>Has it been tested?</b></summary>
<br>

The checker has been tested on human and AI text. The skill as a whole has not been benchmarked on live agents.

</details>

<details>
<summary><b>What's in this repo?</b></summary>
<br>

| File | Contents |
|---|---|
| [SKILL.md](SKILL.md) | The skill. Works on its own |
| [scripts/check.py](scripts/check.py) | Optional checker for AI phrasing |
| [references/patterns.md](references/patterns.md) | Longer catalogue of LLM writing patterns, with dates |
| [references/sources.md](references/sources.md) | The research behind the rules, and how much of each source was read |
| [demo/wordgait.mp4](demo/wordgait.mp4) | The demo video |

The current version is 1.2.0, which added the deep clean and the checker and keeps more of your own sentences. Version 1.0.0 was published as "Humanly".

</details>

## Still sounds like AI?

[Open an issue](https://github.com/radwahamada1/wordgait/issues/new) with your prompt and the reply you got.

[MIT license](LICENSE)
