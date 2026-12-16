#!/usr/bin/env python3
"""List common signs of LLM writing in a text, with line numbers.

Usage:
    python check.py draft.md
    some-command | python check.py
    python check.py draft.md --json

It reads the text and prints what it finds. It changes nothing, uses no
network, and needs only Python 3.8+. English only.

The result is a list of places to look at. It is not a probability that a text
was written by AI, and a clean result does not mean a detector will agree.
Quoted lines (starting with ">") and code are skipped.
"""
import json
import re
import statistics
import sys
import unicodedata

# (kind, weight, pattern). Weight 2 = rarely survives a careful edit.
# Weight 1 = normal alone, suspicious in a cluster.
RULES = [
    ("chat leftover", 2, r"\b(i hope this helps|let me know if you(?:'d| would)? (?:like|need|have)|feel free to|great question|as an ai(?: language)? model|as of my last (?:update|knowledge)|happy to help)\b"),
    ("chat leftover", 2, r"^(?:certainly|absolutely|of course|sure)[!,.]"),
    ("placeholder or tracking", 2, r"\[(?:your|insert|company|name|date|link)\b[^\]]*\]|utm_source=(?:chatgpt|openai|copilot)|oaicite|\bINSERT_\w+"),
    ("signposting", 2, r"\b(it(?:'s| is) (?:important|worth|crucial|essential) (?:to (?:note|remember|mention|understand|consider)|noting|mentioning)|let's (?:dive|delve|explore|break (?:it|this) down)|dive (?:in|into|deep)|here's the (?:thing|kicker)|here are (?:some|a few|the) (?:key|tips|things|reasons|ways))"),
    ("recap", 2, r"(?:^|(?<=[.!?] ))(?:in (?:conclusion|summary|short|essence)|overall|ultimately|to (?:sum up|summarize)|all in all)\b,?"),
    ("stock opener", 2, r"\b(in today's (?:[\w-]+ ){0,3}(?:world|landscape|age|era|environment)|i hope this (?:email|message) finds you well|i wanted to reach out|in the (?:ever|rapidly)[ -](?:changing|evolving)|when it comes to)\b"),
    ("staged contrast", 2, r"\b(?:is|are|was|were|it's|that's|isn't|wasn't|aren't|not) (?:not )?(?:just|only|merely|simply|about)\b[^.!?\n]{2,80}?(?:\bbut\b|[,;—–-] ?(?:it|they|this|that)(?:'s|'re| is| was| are))"),
    ("staged contrast", 2, r"\b(?:it|this|that)(?:'s not| is not| isn't| wasn't| was not) [^.!?\n]{2,60}[.;,—–] ?(?:it|this|that)(?:'s| is| was)\b"),
    ("staged contrast", 2, r"\bnot (?:a |an )?mere(?:ly)?\b|;\s*(?:rather|instead),"),
    ("staged contrast", 1, r"\bless about\b[^.!?\n]{2,60}\bmore about\b|\bnot only\b"),
    ("inflated significance", 2, r"\b((?:stands|serves) as|(?:is|was|as) a testament to|plays? an? (?:\w+ )?(?:crucial|vital|key|pivotal|significant|important|essential) role|(?:pivotal|turning|defining) (?:moment|point)|(?:reflects|marks|signals) a (?:broader|wider|shift|significant|pivotal)|game[- ]changer|paves? the way|setting the stage|at the heart of|in the realm of)\b"),
    ("tacked-on analysis", 2, r", (?:thereby |thus |further )?(?:highlighting|underscoring|emphasi[sz]ing|reflecting|showcasing|ensuring|fostering|enhancing|demonstrating|illustrating|reinforcing|cementing|solidifying|enabling|allowing|making it|contributing to)\b"),
    ("teaser question", 2, r"\b(?:the (?:result|best part|catch|takeaway|lesson|answer|kicker|problem)|why|so what)\?\s+[A-Z]"),
    ("worn metaphor", 2, r"\b(ticking time bomb|cast(?:s|ing)? a (?:long )?shadow|at a crossroads|double-edged sword|tip of the iceberg|(?:form|forms|is|are) the (?:bedrock|cornerstone|backbone|lifeblood)|beacon of|paradigm shift|breath of fresh air|delicate (?:balance|dance)|a stark reminder|shed(?:s|ding)? light (?:up)?on|the fabric of|only time will tell)\b"),
    ("inflated significance", 1, r"\b(?:the (?:reality|truth) is(?: that)?|it is imperative|it's imperative|cannot be overstated|more than ever|broader (?:implications|conversation|context))\b"),
    ("vague source", 1, r"\b(?:(?:many |some )?(?:experts|critics|observers|researchers) (?:say|argue|agree|believe|suggest|note)|studies (?:show|suggest|have shown)|research (?:shows|suggests)|it is (?:widely|generally|often) (?:believed|considered|recommended))\b"),
    ("stock word", 1, r"\b(delv(?:e|es|ing)|tapestry|testament|pivotal|crucial|underscor(?:e|es|ed|ing)|showcas(?:e|es|ed|ing)|vibrant|intricate|intricacies|meticulous(?:ly)?|multifaceted|seamless(?:ly)?|robust|leverag(?:e|es|ed|ing)|foster(?:s|ed|ing)?|bolster(?:s|ed|ing)?|garner(?:s|ed|ing)?|elevate(?:s|d)?|empower(?:s|ed|ing)?|unlock(?:s|ed|ing)?|navigat(?:e|es|ing) the|landscapes?|myriad|nuanced|profound(?:ly)?|bastions?|imperative|complexit(?:y|ies)|comprehensive|holistic|transformative|invaluable|ever-evolving|cutting-edge|resonat(?:e|es|ed|ing)|embark(?:s|ed|ing)?|nestled|groundbreaking|enduring|streamlin(?:e|es|ed|ing))\b"),
    ("stiff connector", 1, r"^(?:additionally|moreover|furthermore|consequently|notably|importantly)\b,?"),
    ("stiff connector", 1, r"(?<=[.!?] )(?:Additionally|Moreover|Furthermore|Consequently|Notably|Importantly)\b,?"),
    ("dressed-up verb", 1, r"\b(utili[sz](?:e|es|ed|ing)|facilitat(?:e|es|ed|ing)|boasts?|endeavou?rs?|commenc(?:e|es|ed|ing))\b"),
    ("generic advice", 1, r"\b(?:a (?:wide|broad|diverse) (?:range|variety|array) of|a variety of|there are (?:many|several|a few) (?:different )?(?:reasons|factors|ways|things)|can vary depending on|depending on (?:a (?:number|variety) of|your specific))\b"),
    ("bold lead-in bullet", 1, r"^\s*(?:[-*•]|\d+\.)\s+\*\*[^*]+\*\*"),
    ("emoji marker", 1, r"^\s*(?:[-*#]+\s*)?[\U0001F300-\U0001FAFF\u2600-\u27bf]"),
]
RULES = [(k, w, re.compile(p, re.I | re.M)) for k, w, p in RULES]
TRIPLE = re.compile(r"\b[\w'-]+(?: [\w'-]+)?, [\w'-]+(?: [\w'-]+)?,? and [\w'-]+", re.I)
INVISIBLE = {"\u200b", "\u200c", "\u200d", "\u2060", "\ufeff", "\u00ad", "\u202f"}


def blank(match):
    """Replace skipped text with spaces so line numbers stay correct."""
    return re.sub(r"[^\n]", " ", match.group(0))


def prepare(text):
    text = text.replace("\r\n", "\n").replace("’", "'").replace("‘", "'")
    text = re.sub(r"\A---\n.*?\n---\n", blank, text, flags=re.S)
    text = re.sub(r"^```.*?^```", blank, text, flags=re.S | re.M)
    text = re.sub(r"`[^`\n]+`", blank, text)
    return re.sub(r"^>.*$", blank, text, flags=re.M)


def check(text):
    raw, text = text, prepare(text)
    found = []

    def add(kind, weight, pos, sample):
        found.append({"line": text.count("\n", 0, pos) + 1, "kind": kind,
                      "weight": weight, "text": " ".join(sample.split())[:90]})

    for kind, weight, rx in RULES:
        for m in rx.finditer(text):
            add(kind, weight, m.start(), m.group(0))

    for i, ch in enumerate(raw.replace("\r\n", "\n")):
        # Joiners are legitimate inside emoji and in scripts such as Arabic.
        if ch in INVISIBLE and not (ch in "\u200c\u200d" and not raw.isascii()):
            found.append({"line": raw.count("\n", 0, i) + 1, "kind": "invisible character",
                          "weight": 2, "text": unicodedata.name(ch, hex(ord(ch)))})

    words = len(re.findall(r"[A-Za-z']+", text))
    per100 = 100 / max(words, 1)

    dashes = [m.start() for m in re.finditer("—| – ", text)]
    if len(dashes) >= 2 and len(dashes) * per100 > 0.8:
        add("many dashes", 1, dashes[0], f"{len(dashes)} in {words} words")

    triples = list(TRIPLE.finditer(text))
    if len(triples) >= 2 and len(triples) * per100 > 1.2:
        for m in triples:
            add("group of three", 1, m.start(), m.group(0))

    prose = "\n".join(l for l in text.split("\n") if not re.match(r"\s*(?:[-*|#]|\d+\.)", l))
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", prose) if len(s.split()) > 1]
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) >= 8 and statistics.pstdev(lengths) / statistics.mean(lengths) < 0.32:
        add("even sentences", 1, 0, f"{len(lengths)} sentences, average {statistics.mean(lengths):.0f} words, little variation")

    openers = [" ".join(s.lower().split()[:2]) for s in sentences]
    for o in sorted(set(openers)):
        if openers.count(o) >= 3 and openers.count(o) / len(openers) > 0.2:
            add("repeated opening", 1, 0, f'"{o}" starts {openers.count(o)} of {len(openers)} sentences')

    paras = [len(p.split()) for p in re.split(r"\n\s*\n", prose) if len(p.split()) > 15]
    if len(paras) >= 4 and statistics.pstdev(paras) / statistics.mean(paras) < 0.18:
        add("even paragraphs", 1, 0, f"{len(paras)} paragraphs of about {statistics.mean(paras):.0f} words")

    found.sort(key=lambda f: (f["line"], -f["weight"]))
    return {"words": words, "strong": sum(f["weight"] == 2 for f in found),
            "weak": sum(f["weight"] == 1 for f in found), "found": found}


def main():
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if a != "--json"]
    if args and args[0] in ("-h", "--help"):
        print(__doc__)
        return
    if args:
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()
    result = check(text)
    if "--json" in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    for f in result["found"]:
        print(f"line {f['line']:<4} {'!!' if f['weight'] == 2 else ' .'} {f['kind']}: {f['text']}")
    print(f"\n{result['strong']} strong (!!) and {result['weak']} weak (.) signs in {result['words']} words.")
    print("Fix every strong one. Weak ones matter when several sit close together.")


if __name__ == "__main__":
    main()
