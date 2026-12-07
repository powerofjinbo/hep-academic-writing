# paper_check.py (version 1.1; counting code textnum 1.1)

`paper_check.py` measures a LaTeX paper and lists passages for a second look; with `--diff` it compares
two versions. It replaces the checkers of the older skills (`style_check.py`, `andre_style_check.py`)
and contains the counting code of `textnum.py` 1.1, with one name fewer in its list of software names.
It judges nothing: a count is a count of surface features, a flag asks the writer to reread a passage.
One file, Python 3.9 standard library, no network. The input is read as data: nothing in it is
executed, and no file outside the directory of the main file is read. A paper of 8,000 words takes
about a second; `--diff` reads both versions and takes about twice as long.

## Run it

    python3 -I -B scripts/paper_check.py MAIN.tex [MORE.tex ...] [options]
    python3 -I -B scripts/paper_check.py --diff OLD_MAIN.tex NEW_MAIN.tex [--json] [--max-flags N]

The path is relative to the folder of the skill. `-B` keeps Python from writing a `__pycache__`
directory. `\input`, `\include`, `\subfile` and `\import` are followed; several files are read as one
draft. Only LaTeX is read: pasted text can be saved as a `.tex` file without a preamble, with every
percent sign written `\%`. For `--diff`, keep the authors' file and write the edited version beside it.

| option | meaning |
|---|---|
| `--profile NAME` | which corpus range is printed first in the summary: `ml-method` (default), `proposal`, `experimental`, `letter` |
| `--only LETTERS` | print some sections only, for example `--only SE` or `--only B,F` (S, A to F, H; G with `--diff`) |
| `--max-flags N` | passages listed per kind of flag: 12 by default, every entry by default with `--diff`; 0 lists all. The counts are always complete |
| `--known A,B` | acronyms that need no definition in this paper |
| `--json` | the same data as JSON (keys `S`, `A` to `F`, `H`; `G` with `--diff`) |
| `--top N`, `--scope all\|main`, `--dump` | as in textnum: densest paragraphs listed in B; whether abstract and appendices are in scope; every sentence as it was read, with the values counted |
| `--diff OLD NEW` | compare two versions (section G) |

Exit code 0, also when `--diff` finds differences; 2 when a file is missing. `--dump` is the way to
check any count by eye.

## How to read the report

The summary (S) puts the draft beside corpus ranges. Sections A to D are measurements. Sections E, F
and H list passages. Three rules hold for all of them.

- A corpus range is not a target. It says where sixteen of the seventeen corpus papers lie. No text
  should be changed only to move a number, and a value outside a range is not a fault.
- A flag asks for a second look. Over the seventeen corpus papers (105,000 words) there are, per 1,000
  words, 1.4 number-list paragraphs, 1.7 sentences of 45 words or more, 2.3 repeated long sequences
  and 0.8 uses of the stock phrases of E(c). No corpus paper has a sentence of E(g) or a paragraph
  with three or more multiples or fractions in words. Decide for each flagged passage whether the
  reader is served; many stay as they are.
- Every listed passage has file and line: the source file and line where the sentence, caption or
  command starts.

## S. Summary and corpus ranges

For 28 measures of sections B, C and D the draft's value stands beside the smallest, the largest and
(in parentheses) the median value of five groups of papers.

| group | papers |
|---|---|
| ML-method papers (`ml-method`) | W_TRACK, W_NONHELICAL, W_UNCERT, W_MUONISO, W_CALOSIM, W_QUIRK |
| proposal and phenomenology papers (`proposal`) | W_TOP, W_MONOW, W_TRIBOSON, W_CHARM, W_TIME, W_HNL |
| Frankenthal, own voice (`experimental`) | A_SAC, A_PROC |
| CMS letters (`letter`) | A_IDM, A_ETA |
| written before 2023 | A_SAC, A_PROC, W_UNCERT, W_TRIBOSON |

W_* are papers of the Whiteson group, A_* documents led by Frankenthal. The ranges come from the
textnum 1.1 reports of the corpus papers; the checker gives the same values on each source. A_SCOUT
(37,000 words) is in no group, and two groups hold two papers each. The papers written before 2023
cannot have been drafted with a language model.

Below the table, the monotony index of the draft stands beside the same index after its sentences
were shuffled 300 times inside the paragraph sizes (mean, standard deviation, range; seeded, so the
figures repeat). In the corpus 14 of 17 papers lie at or above their shuffled mean and none more than
one standard deviation below it; a draft below every shuffle alternates its lengths more than chance
does. The summary ends with the number of passages listed in E, F and H.

## A to D. The textnum measurements

These sections are textnum 1.1: same counts, same text, same JSON keys (checked on W_TRACK, A_SAC and
A_IDM). **A. Cleaning:** comments, preamble, floats, tables, bibliography and back matter are removed;
macros defined in the source or in local `.sty` and `.cls` files are expanded; displayed formulas
become `EQN`, inline formulas stay as text so that their numbers can be read, `\ref` becomes `REF`,
citations vanish. Paragraphs end at a blank line, a heading or a list item; sentences at `. ! ?`
before a capital, with the usual abbreviations protected. Check the section table first: a heading
missing there was not recognised. **B. Quoted values:** a numeral in running text that reports a
quantity, in four classes: `a` with an uncertainty, `b` percent, `c` with a unit, decimal or power of
ten, `d` other numerals above 12 or right of `= < >`. Integers up to 12 without a unit and number
words are listed apart as "small". Never counted: figure, section and equation numbers, years,
versions and names (Pythia 8, CP5), ordinals, exponents, and everything in tables, displayed formulas
and the bibliography. **C. Rhythm:** sentence lengths, shares of short and long sentences, the
monotony index (share of adjacent sentences in a paragraph whose lengths differ by at most three
words), the longest runs of short and of long sentences (these may cross a paragraph break), and the
lengths of every paragraph. **D. Patterns:** fourteen word and punctuation patterns with count, rate,
breakdown and three examples (antithesis frames, dashes, colon followed by a clause, signposts,
hype vocabulary, participial tail, "First, ... Second," sequences, This/These openers, first person,
questions, parenthetical asides, semicolons, "respectively", turn openers).

Known errors: no TeX engine, so conditionals other than `\iffalse` keep both branches; a macro from a
package outside the source directory stays one unknown word; one-letter units can misfire; a count
between 2005 and 2035 without a unit is read as a year; a sentence is not split after a single
capital and a full stop ("-20 °C. The"); the patterns are matched without parsing.

## E. Passages to reread

Running text in scope (`--scope`); captions only in (d).

- **(a) Number-list paragraphs.** Six or more quoted values, more than five per 100 words (paragraphs
  of 40 words or more), or two or more values with an uncertainty: the test of
  `references/results-and-figures.md`. Reasons, first words, values and the multiples and fractions in
  words are printed. A second list gives each paragraph with three or more multiples or fractions in
  words ("twice", "half", "three times", "one third", "a fifth of"): a comparison or a list of
  criteria made in words, which the value count does not see. A paragraph that defines settings (cuts,
  sample sizes) is flagged like one that recites results.
- **(b) Runs.** Three or more consecutive sentences of at most 14 words, and of at least 30 words,
  inside one paragraph. 14 is the threshold of the corpus measurement of choppy prose (0 to 4 runs per
  paper, none in eight papers). Formula-heavy sentences look shorter than they read.
- **(c) Repeated frames.** Word sequences of three to six words that occur four times or more, with
  three locations; formulas count as `MATH`, numbers as `NUM`, references as `REF`, and a sequence does
  not cross punctuation. Left out: sequences with fewer than two content words; names; a bare noun
  phrase ("the signal region", "signal and background", "the parameter of interest"); one preposition
  plus a noun phrase unless it occurs six times ("in the control region"); a sequence that overlaps a
  listed longer one in three quarters of its places. Then the count of seven stock phrases: two
  defining formulas ("referred to as", "is defined as") and five that the older checkers flagged ("in
  order to", "it is worth", "note that", "as follows", "the fact that"). Each occurs in the corpus, so
  the count describes a habit. Without a parser, a term with a verb form or a preposition can be listed
  ("trained on simulation"), and so can a fragment of a longer phrase ("TeV in effective").
- **(d) Long repeated sequences.** Eight or more words (six of them real words) that occur twice or more
  in the running text or the captions, with all locations: a caveat, a qualifier or a result stated
  twice, also one repeated on purpose in the conclusions. Repeats only between captions come last.
- **(e) Same first word.** Three or more consecutive sentences of one paragraph that open with the
  same word.
- **(f) Sentences of at least 45 words,** longest first, marked when they hold a colon, a semicolon or
  an enumeration.
- **(g) Bookkeeping register.** Sentences that narrate how the work was run or recorded: "we recorded",
  "fixed in advance", "fixed before", "unless stated otherwise", "by construction", "as written", "the
  written rules", with the share per section. Such a sentence may state something that bears on the
  validity of a result (a frozen test set, a comparison fixed before the data were seen, a departure
  from that plan), and that statement stays, once, where it applies. The flag shows where the same fact
  is repeated, or where a rule gets a sentence of its own before each outcome.

## F. Headline numbers

Every value of class `a` or `b` in the abstract, the introduction and the conclusions is listed with
every other place where the same value stands at the same or a finer rounding (in an invented example,
12.4% in the abstract matches (12.43 ± 0.21)% in the results and 12.43 in a table). In running text and
captions the unit must agree; a table cell matches on the numeral alone. Values found nowhere in the
body, captions or tables are listed at the end. The introduction is the section titled Introduction
(or the first section), the conclusions any top-level section whose title holds conclusion, summary
or outlook. Errors: a short numeral such as "5%" matches unrelated cells ("5.2"); a headline value in
words ("one third") is not seen; figures cannot be read.

## G. `--diff OLD_MAIN.tex NEW_MAIN.tex`

Both versions are read in full, and a summary comes first. Every line is either an intended change
that goes into the report to the authors or an error to undo.

**A value is one item:** a numeral with its sign, its uncertainties (each ± term, the compact form
1.234(12), and an asymmetric uncertainty `^{+a}_{-b}`, whose digits are read from the formula), its
percent sign, its power of ten and its unit. "(12.4 ± 0.3)%" is one item, and "12.4%" another form of
it. A value written without a unit matches the same value with one ("71 ± 2" and "71 ± 2 μm").

**G1 Numbers.** The sentences of the two versions are paired (G6), and every value of OLD is accounted
for. *In place*: the same item stands in the sentence that its sentence became (only counted).
*Moved*: it stands elsewhere, with its sentence in another section or in another sentence; two values
exchanged between two sentences show as two moves. *Changed in its sentence*: its sentence holds
another form, named as rounded, more digits, digits changed, sign changed, uncertainty dropped, added,
rounded or changed, unit written, percent sign dropped. *Left its place*: no form of it stands in its
sentence any more. A value that left its place, and the old form of a changed value, get a status:

- "removed here; still in the running text": the same item stands elsewhere in the text of NEW;
- "still in a table or caption": a caption or a table cell of NEW prints the same numeral with the same
  uncertainty (a value given without one matches the numeral with or without one); the table, row,
  column header and cell are printed;
- "still in a table or caption at a finer rounding": more digits that round to the value and to its
  uncertainty (values of two or more significant digits only);
- "NO LONGER PRINTED EXACTLY ANYWHERE": none of these. The same numeral with another uncertainty in a
  table is printed as a hint, to check whether it is the same quantity; it never counts as a match.

New values are listed with where OLD had them; then the small integers and number words whose count
changed ("five 0->1" when "4.8 ns" became "about five nanoseconds"). Caption values are accounted for
in the same way. A table row is named by as many leading cells as make it unique; the header is the
rows above the first row with a number; an uncertainty in the next column belongs to the value before.

**G2 Tables,** matched by the `\label` of their float (else by position), cell by cell. A cell whose
numerals differ is marked NUMBER CHANGED; this count must be zero after a polish.

**G3 Citation keys, `\label`, `\ref` targets, formulas and acronyms:** lost, added, count changed.
Formulas are compared as strings after macro expansion; an inline formula that holds only a value is
compared in G1 instead.

**G4 Verdict and hedge words:** may, might, could, can, cannot, would, should, suggest, indicate,
appear, seem, (un)likely, possibly, expected, attribute(d), we interpret, consistent with, within
uncertainties, not established, does not establish, not resolved, not, no / never / none, at most, at
least, more than, less than, roughly, about (before a quantity), nearly, approximately, mainly,
mostly, largely, typically, significant(ly), measurably, although, to our knowledge, to a good
approximation: counts, then each OLD sentence (with what became of it) whose count changed.

**G5 Sections:** words, sentences and quoted values before and after, matched by level, titles, order.

**G6 Sentences,** by section of OLD, OLD above NEW: every sentence changed, moved with the same words,
cut in two or more, joined from two or more, deleted or added, with the words that differ ("edits";
"rewritten" when fewer than half agree). Pairing: identical sentences first, then pairs that share half
of their words anywhere, then, in the gaps between pairs that kept their order, pairs that share a
third of their words and three content words. The longest run of pairs in order stays in place and the
other pairs are moves, so a reordered paragraph shows as moves, not as deletions and additions; a
sentence that went to another section is a move. A cut or a join is recognised when the extra part
shares most of its words with the other sentence.

Workflow: keep the old source tree, edit a copy, run `--diff`, and account in the report for every
value that moved, changed or left (each NO LONGER PRINTED EXACTLY ANYWHERE by name), every G2 and G3
difference, every hedge change, and every moved, joined, cut or deleted sentence. Errors: values are
compared as written ("0.5" against "0.50" is "more digits"); a value moved into a figure is "no longer
printed exactly anywhere", because figures are not read; a sign is seen only directly before the
numeral; a sentence rewritten beyond recognition shows as deleted and added, and different sentences
that share many words can be paired; the unit of a table cell is not compared (the header is printed);
asymmetric digits are read only from an inline formula of the same sentence, else "(+/−)" is printed.

## H. Acronyms, floats and references, captions, terms, voice

- **H1 Acronyms** used before the definition, never defined, defined only in the abstract, or used in
  the abstract without a definition. A definition is "Long Form (ACR)", "ACR (long form)", "referred to
  as ACR" or "ACR stands for"; standard HEP acronyms, program names and names followed by a citation
  need none; add others with `--known`. An apposition ("the working point, WP") is missed.
- **H2 Floats and references:** `\ref` without `\label`, a label defined twice, a `\label` before the
  `\caption`, a float without label or never referenced, a figure or table first cited before a
  lower-numbered one, an appendix never referenced; and pointer sentences of at most 22 words whose
  subject is the float ("Table 3 lists the results.") that close their paragraph.
- **H3 Captions:** opening class (bare noun phrase, article, panel word, other), words and sentences.
  Listed: a caption that opens with an article or a clause, whose first sentence is a full sentence,
  that has more than 100 words, or that says "we". By this classifier all 27 captions of A_SAC and
  A_PROC open with a bare noun phrase; the median caption runs from 24 words (A_PROC) to 70 (A_IDM)
  in the five F documents and from 15 to 75 words over the seventeen papers.
- **H4 Term variants:** "bi-modal" and "bimodal", "data set" and "dataset", "Gaussian" and "gaussian",
  American and British spelling, "parametrization" and "parameterization".
- **H5 Voice:** share of sentences with a passive (a form of "be", at most two adverbs, a participle)
  in abstract, main text, appendix and captions; "It is found that" openings; paragraphs of eight or
  more sentences. The main text of A_SAC has a passive in 42% of its sentences, A_IDM in 55%, W_TRACK in
  26%. Passives without "be" are missed.

## What was ported, and what was dropped

Ported: acronyms, float and label tests, passives and term variants (`style_check.py`); caption form,
runs of one first word, the 45-word test and paragraph statistics (`andre_style_check.py`). Dropped:
Markdown and PDF input; late verbs, vague claims and the inflated-word list (they need a tagger or push
numbers into prose); flags on single connectors (the corpora disagree); ranges with marks.

## Tested on

- The seventeen corpus papers: every report runs; sections A to D agree with textnum 1.1; the ranges
  of section S are recomputed from the checker's counts without a difference; the flag rates and the
  shuffle figures above come from these runs; each paper compared with itself reports no difference.
- Two versions of an invented study with sixteen planted changes (a text-only value deleted while a
  table holds the numeral with another uncertainty, an uncertainty dropped, a rounding, a sign change,
  a unit written, an asymmetric uncertainty changed, two values exchanged between sentences, a sentence
  moved to another section, a value moved into a caption, an uncertainty in the next table column, a
  table cell changed, two hedge changes, two sentences joined, one cut in two, a reordered paragraph):
  each is reported as described above. Two unrelated corpus papers compared: the run completes.
