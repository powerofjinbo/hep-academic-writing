# hep-academic-writing

A Claude skill for drafting, restructuring and polishing physics papers so that they read as a physicist wrote them. It covers experimental, phenomenological and machine-learning-for-HEP papers, thesis chapters and proceedings, and it works on three things: the architecture of sections and paragraphs, a human voice (neither stiff academic prose nor a string of short sentences), and results told as a story, without listing in the text the numbers that the figures and tables already show.

The skill replaces two earlier ones and merges what they taught: `hep-paper-writing` (the earlier content of this repository, then called `hep-writing-skill`, the style of five papers of Daniel Whiteson's group) and `andre-paper-writing` (repository `andre-wr-skill`, the style of Andre Frankenthal). Install this one in their place.

## The corpus

Seventeen papers, measured with one tool and read by hand: sixteen in full, and the 37,000-word CMS review in part (59% of its words).

| Group | Papers |
|---|---|
| Whiteson group, UC Irvine (12) | six search or phenomenology proposals and six ML-method papers, 2021 to 2026: arXiv 2105.08742, 2112.00137, 2311.00121, 2311.13578, 2306.15737, 2410.00269, 2411.05996, 2505.02937, 2510.16107, 2509.08878, 2605.11071, 2609.32054 |
| Andre Frankenthal (5) | a detector paper (1809.10840) and a proceedings contribution (1910.00764) in his own voice; two CMS letters (2305.11649, 2305.04904) and a CMS review (2403.16134) whose writing he led |

Four of the papers date from before 2023 and cannot have had help from a language model. The skill calls a habit established human practice only if those papers, or the two collaboration letters, show it. Every statement about practice carries its count or is marked as judgement, and every range describes the corpus; none is a quota. `references/corpus-and-measurements.md` lists the papers, the counting rules and the measured tables.

## Folder layout

```
SKILL.md                              the evidence, eleven principles, the profiles, how far a polish goes,
                                      what never changes, how to work, orders of jobs, checklist
references/
  architecture.md                     skeletons by genre, introductions, method and results sections, openers and closers, caveats, conclusions
  voice.md                            rhythm, the two failure modes, human habits, the audit of language-model patterns, the register of a log
  results-and-figures.md              numbers in prose, narrating figures and tables, comparisons, uncertainties, captions, figure design, equations
  profiles.md                         where the writers differ, measured tables, Frankenthal's lexicon against CMS house style, the default
  journal-style-aps.md                the APS rules that bear on text, numbers, floats, captions, abbreviations
  editing-and-reporting.md            the two depths of a polish, the inventory and the reread for drift, the three passes,
                                      restructuring, drafting from notes, the report format
  corpus-and-measurements.md          the seventeen papers, eras, counting rules, measured tables, slips not to copy
scripts/
  paper_check.py                      measures a LaTeX draft and lists passages to reread; --diff compares two versions
  README.md                           options and counting rules of the checker
```

## Install

For Claude Code, copy or clone this folder into your skills directory under the skill's name:

```bash
git clone https://github.com/powerofjinbo/hep-academic-writing.git ~/.claude/skills/hep-academic-writing
```

Restart Claude Code. The skill triggers on requests about writing a physics paper, or call it with `/hep-academic-writing`. If the two earlier skills are installed, remove their folders so that only one of the three answers.

## Use

Ask in your own words. Two examples:

- "Polish Section 4 of `main.tex`. It reads like a list of numbers and like a machine wrote it. Keep every number and all LaTeX as they are, and tell me what you changed."
- "Here are my notes, in Chinese, on the test-beam results. Write the results section and the captions the way Andre Frankenthal would."

A bare "polish" gets a light edit: sentences are reworded and may move inside their subsection, and the values stay in the prose. A request such as the first example, or "make it read as a physicist wrote it", gets a full polish: paragraphs may be reordered inside a subsection, passages rewritten result-first, and values that a table or figure also holds may leave the prose. At both depths no number changes its value, and headings, floats and the order of sections stay.

Claude returns the text first, then a short report under fixed headings: changes, what moved or was removed, the inventory of numbers and citations before and after, questions for the authors, what is proposed and not done, and the journal conventions that were applied.

## The checker

```bash
python3 -I -B scripts/paper_check.py main.tex              # measure a draft and list passages to reread
python3 -I -B scripts/paper_check.py --diff old.tex new.tex   # every number, citation, label, formula, hedge and sentence that changed
```

It needs only the Python standard library, follows `\input`, executes nothing in the draft and reads no file outside the folder of the main file. It counts surface features and judges nothing: a flag asks for a second reading, and a figure inside a corpus range proves nothing about the text.

## A note on quotes and examples

The quotes in this skill are short verbatim excerpts from the arXiv sources of the cited papers, given with the paper's tag and the line of the source, and used only to describe style. The papers themselves are not part of this repository. Examples marked "invented" follow made-up studies with made-up numbers; none is a real result, and none may be carried into a paper.
