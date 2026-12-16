# Sources

Research done on 16 December 2026. The "read" column says how much of each source was consulted, because several were read only in part. Check the original before quoting a figure.

## Research on AI and human writing

| Source | Read | What it contributed |
|---|---|---|
| [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | Full page | Most of the pattern catalogue, the vocabulary periods, the list of unreliable signs, and the warning that signs are symptoms of a deeper problem |
| [Reinhart et al., "Do LLMs write like humans?"](https://arxiv.org/html/2410.16107v2), PNAS 2025 | Full preprint | Tuned models overuse participial clauses and nominalisations and adapt less to genre; base models sit closer to human rates. Basis for the plain-verb and register advice |
| [Kobak et al., excess vocabulary](https://arxiv.org/abs/2406.07016), Science Advances 2025 | Search extracts | The post-2022 jump was in style words, which supports looking at phrasing separately from subject matter |
| [Russell et al., frequent ChatGPT users as detectors](https://arxiv.org/html/2501.15654v2), ACL 2025 | Part, plus extracts | Experienced readers still identified AI articles after "humanising", using originality and clarity as well as vocabulary. Basis for rewriting ideas in place of swapping words |
| [Chakrabarty et al., "Can AI writing be salvaged?"](https://arxiv.org/html/2409.14509v5) | Part, plus extracts | Professional writers' seven categories of problem, including cliché, needless exposition, and lack of specificity. Writers' edits were preferred to LLM edits, and both to unedited output |
| [Shaib et al., "Measuring AI slop in text"](https://arxiv.org/html/2509.19163v2) | Part, plus extracts | Relevance, density and tone were the strongest predictors of a "slop" label, and criteria varied with purpose. Basis for putting substance ahead of style in the review |
| [Jiang and Hyland, "Does ChatGPT write like a student?"](https://ueaeprints.uea.ac.uk/id/eprint/97952), Written Communication 2025 | Search extracts | Student essays engage the reader more than ChatGPT essays |
| [Biber, "Register as a predictor of linguistic variation"](https://jan.ucc.nau.edu/biber/Biber/Biber_2012.pdf), 2012 | Search extracts | Language use differs so much by register that a general average misleads. Basis for the section on contexts |

## Personal style and preserving meaning

| Source | Read | What it contributed |
|---|---|---|
| [Wang et al., "Catch Me If You Can? Not Yet"](https://arxiv.org/html/2509.14543v1), EMNLP Findings 2025 | Part, plus extracts | Writing samples help models match a person's style, adding more samples helps little, and informal writing is hardest to imitate |
| [Jemama and Kumar, "How Well Do LLMs Imitate Human Writing Style?"](https://arxiv.org/abs/2509.24930), 2025 | Abstract | Example-based prompting far outperforms zero-shot; matching style and evading detection are separate things |
| ["How LLMs Distort Our Written Language"](https://arxiv.org/abs/2603.18161), 2026 preprint | Abstract and part | LLM edits shifted meaning even when told to change only grammar. Basis for the editing section and for checking meaning first and last |
| ["Can You Make It Sound Like You?"](https://arxiv.org/html/2604.24444), ACL 2026 | Part, plus extracts | People who post-edited LLM drafts moved them toward their own style, but the drafts stayed closer to LLM text |
| [Agarwal et al., homogenising toward Western styles](https://arxiv.org/abs/2409.11360), CHI 2025 | Search extracts | AI suggestions moved Indian participants toward American style. Basis for keeping dialect intact |

## Test data for the checker

The [HAP-E corpus](https://huggingface.co/datasets/browndw/human-ai-parallel-corpus) from Reinhart et al. pairs human texts with continuations by GPT-4o and Llama 3. `scripts/check.py` was adjusted on a sample of 4,800 texts, then run on a second sample of 3,000 that may overlap slightly. In essays, blogs and news the widest gaps between tuned models and people were in even sentence length, tacked-on "-ing" analysis, stock words, worn metaphors and inflated significance. Groups of three separated them poorly in the first sample (1.5 times the human rate) and better in the second (6 times).

## Detector tests

The rewrites were made by Claude while developing this skill, so these are small, informal checks.

**ZeroGPT**, 16 December 2026, one short excerpt per text:

| Starting text | As it started | After a full rewrite |
|---|---|---|
| GPT-4o-mini news article (HAP-E) | 100% | 100% |
| GPT-4o-mini academic text (HAP-E) | 100% | 100% |
| Two LinkedIn-style posts written by Claude | 100%, 100% | not rewritten |
| Newspaper article by people, 2004 (HAP-E) | 0% | 0% |
| Student's blog post (HAP-E) | 0% | 0% |
| Travel blog post (HAP-E) | 0% | 45% |

The travel post scored 0% when it was edited again with the author's own sentences kept. One of the LinkedIn-style posts first showed 0%, then 100% on two repeats; the first reading may have been left over from the previous text. The rule to keep the user's own sentences comes from this test.

**[Desklib AI text detector v1.01](https://huggingface.co/desklib/ai-text-detector-v1.01)**, run locally on the same day. On HAP-E blogs, news and academic texts it scored 34 of 36 human texts below 50% and 34 of 36 GPT-4o texts above 50%. It was not checked on known Claude text, and it gave 1.7% to a post written entirely by Claude, so low scores on Claude's rewrites may mean that it misses Claude's writing.

| Text | Original | Full rewrite | Author's sentences kept |
|---|---|---|---|
| Hiking blog | 0.8% | 29.4% | 2.8% |
| Theme park blog | 0.8% | 4.9% | 0.3% |
| Travel essay | 18.0% | 0.4% | 3.5% |
| Wedding travel blog | 0.4% | 3.1% | 0.6% |
| Student's blog | 0.3% | 3.3% | 0.3% |
| GPT-4o-mini news article | 100% | 2.6% | |
| GPT-4o-mini academic text | 100% | 17.7% | |

The two posts written by Claude scored 52.6% and 1.7%. ZeroGPT gave 100% to both posts and to both rewritten GPT-4o-mini texts.

## Detection tools

| Source | Read | What it contributed |
|---|---|---|
| [Liang et al., detector bias](https://arxiv.org/abs/2304.02819), 2023 | Abstract and extracts | Detectors of the time often flagged non-native English essays as AI-written. Newer tools may differ |
| [GPTZero on perplexity and burstiness](https://support.gptzero.me/articles/9585228410-how-do-i-interpret-burstiness-or-perplexity) | Full page | GPTZero stopped using both measures in autumn 2023, so advice to "raise burstiness" aims at a retired method |
| [Pangram, guide to AI writing patterns](https://www.pangram.com/blog/comprehensive-guide-to-spotting-ai-writing-patterns), 2025 | Full page | A vendor's pattern list, useful though it cites no evidence |

## Related work

[blader/humanizer](https://github.com/blader/humanizer) is an established skill that edits text against Wikipedia's list. Its README was seen in search results only, and no text from it was used here. Wordgait differs in aiming to shape every response as it is written.

## Platform documentation

| Platform | Source | Status |
|---|---|---|
| Skill format | [agentskills.io specification](https://agentskills.io/specification.md) | Read |
| Claude Code | [Skills](https://code.claude.com/docs/en/skills), [memory](https://code.claude.com/docs/en/memory) | Read |
| Claude apps | [Creating skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [personalization](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features) | First read; second from search extracts |
| ChatGPT | [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions), [projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | Read |
| Codex | [Skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Read |
| Cursor | [Skills](https://cursor.com/docs/skills), [rules](https://cursor.com/docs/rules) | Search extracts only; the pages redirected and could not be opened |

The skill specification allows descriptions up to 1,024 characters, while Anthropic's help article gives 200 for the Claude apps. The description here stays under 200 so it works in both.

## Judgement calls

Some advice in the skill is editorial judgement with no study behind it: the 400-word guideline for headers, the single review pass, the order of precedence, and most of the platform-specific notes for LinkedIn and Reddit. Change them freely.
