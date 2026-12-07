---
name: hep-academic-writing
description: Draft, restructure and polish experimental, phenomenological and ML-for-HEP papers, thesis chapters and proceedings so that they read as a physicist wrote them, with a clear architecture, a human voice, neither stiff academic prose nor a string of short sentences, and results told as a story with few numbers in the text. Built on seventeen papers by Daniel Whiteson's group and Andre Frankenthal. Use it whenever the user drafts or revises any part of a physics paper (title, outline, abstract, introduction, methods, results, captions, conclusions), says a draft has no story or is hard to follow, asks to make physics writing clearer, less machine-like or less of a list of numbers, asks for Andre Frankenthal's style ("in Andre's style") or that of Whiteson's group, works on a paper co-authored with either, wants notes (also in Chinese) turned into English text, or wants feedback on a draft or a figure, even without naming this skill. It replaces hep-paper-writing and andre-paper-writing.
---

# Writing physics papers the way physicists write them

## 1. What this skill is

This skill describes how physicists lay out a paper and word it, and gives procedures for drafting, restructuring and polishing in that manner. It rests on seventeen papers, measured with one tool and read by hand (sixteen in full, the 37,000-word review in part): twelve of Daniel Whiteson's group (W) and five documents whose writing Andre Frankenthal led (F), both at UC Irvine.

| Era | Papers (`references/corpus-and-measurements.md` gives their genres) |
|---|---|
| Early, before 2023 | W_UNCERT, W_TRIBOSON (2021); A_SAC (2018) and A_PROC (2019), Frankenthal's own voice |
| Letters, 2023 | A_IDM, A_ETA (CMS letters) |
| Middle, 2023 to 2024 | W_TOP, W_MONOW, W_MUONISO, W_QUIRK, W_CALOSIM; A_SCOUT (CMS review) |
| Late, 2025 to 2026 | W_TRACK, W_NONHELICAL, W_HNL, W_TIME, W_CHARM |

How to read the evidence:

- "13 of 17" counts papers; a rate is per 1,000 words of running text unless stated otherwise; "judgement" marks a statement that rests on reading and no count.
- The early papers predate any help from a language model and the letters passed collaboration review; the late papers may have had such help. A habit is established practice only if the early papers or the letters show it; one that rests on later papers is marked.
- Every range describes the corpus. None is a quota, and no sentence is changed to move a statistic: a text edited toward the middle of every range would itself read as machine-made.
- Quotes are verbatim LaTeX from the arXiv sources (white space collapsed, "[...]" for a cut), cited [TAG:line]; `references/corpus-and-measurements.md` names the file behind each tag. An example marked "invented" uses a made-up study and numbers, which never go into a user's text.
- Frankenthal's own voice rests on A_SAC and A_PROC; in his collaboration documents his habits cannot be told from house style.

## 2. The shared core: eleven principles

Both groups follow these principles in early and late papers alike unless a line says otherwise; section 3 lists where the writers differ.

### Architecture

#### 1. Let the order follow dependence, and set the yardstick before the first result

*Why.* A reader can follow a step only if nothing in it is still to come, and judge a number only against something already in hand.

*How.*
- Order the sections so that each uses only what earlier ones built: problem, data, method, results in a method paper; model, selection, meaning of the limits in a proposal; the order of the work in a detector paper.
- Before the first result value, define the yardstick the results are judged against: the metric, the baseline (run on the same sample with the same settings) or the requirement as a number. The baseline keeps one name.
- Show the map before the parts: a count, a formula or a list that the next paragraphs fill in.
- Define each term at first use, in apposition, a parenthesis or a "where" clause, without a notation section. Lead into a displayed equation with what it computes; follow it with "where" for the symbols and one sentence on what its values mean.
- Name the results section for its content ("Performance", "Interpretation"). What a section called Limitations, Related work or Outlook would hold goes where it is used, unless the venue asks for such a section.

*Evidence.* The metric precedes the first result in all six ML-method papers; a map before the parts in at least 11 of 17; definitions at first use in 17 of 17; no heading of 187 is "Limitations", "Related work" or "Outlook".

#### 2. Open each unit on its purpose or a bridge, and close it on a verdict or a hand-off

*Why.* Readers skim first and last sentences; when these say what the unit is for and what was learned, the skim gives the argument.

*How.*
- A section opens on its purpose, a bridge from what is in hand, or its object (general context and then a turn is a W habit, not a need), and closes on a verdict, a number against its baseline or requirement, a caveat or a hand-off. If it stops on a setting or a bare pointer, move the setting inward when a verdict or a hand-off can come last; otherwise leave the order and ask.
- A paragraph opens on its subject or its case ("In the 3-body case,") and has one job; a connector opens it only for a real turn.
- No recap and no moral: the established closing sentence adds a comparison, a number or a cause.
- Units are linked by a carried noun, each opening on what the last produced; a plan sentence goes only to a section of three or more parts, a locator ("described above") only where a reader would otherwise search.
- In the introduction the gap is one plain sentence at a paragraph edge, and the contribution one sentence that a skimming reader finds at once (section 5 gives the order of jobs).

*Evidence.* Of 74 body sections, 59 open on a purpose, a bridge or the object, and none closes on a recap; a gap in 16 of 17 introductions; "In this paper (Letter, report), we" opens the contribution in 14 of 17.

*Example.* A verdict: "Nevertheless, this separation resolution already meets the PADME tagging requirements." [A_SAC:447]

#### 3. Give each choice its reason in the same sentence, and each caveat its place, once

*Why.* A choice without its reason looks arbitrary; a caveat far from its number leaves it unqualified, and one repeated in full reads as nervousness.

*How.*
- Put the reason in the sentence of the choice, leading ("To ...,") or trailing ("as ...", "since ..."); a cut may carry its price there. A rejected option gets one sentence with its reason.
- Gather the settings (generators, versions, object cuts, training) into one paragraph or table per set-up section, so that none stands between a claim and its evidence; beside a result stays only the setting it depends on.
- State a caveat where the assumption is made, in one clause or sentence, with what still holds when the authors say so. A minor caveat appears once; the principal one may return as a clause in the abstract or introduction when the headline depends on it, and as one sentence in the conclusions, never in full twice.
- Give the verdict of each check in the main text in one sentence; the full check may sit in an appendix, cited where it is needed with its verdict.

*Evidence.* The reason stands with the choice (W_MONOW leaves four settings bare) and the caveat at its assumption in all 17; rejected options in at least 7 of 17; nine of twelve W conclusions name a limitation, no F conclusion does.

#### 4. Build a results passage from a reference point to the headline, its cause, the harder cases and the failure

*Why.* A reader believes a headline after seeing the method reproduce something known, understands it with its cause, and trusts the authors after seeing where the method stops working.

*How.* The parts of a results passage, in the order the corpus most often has them. When drafting, keep this order where the material allows; in a polish, check that the parts are present and no reference point follows its headline, and do not reorder a passage that already argues.
1. A reference point: a baseline, a known answer or a validation.
2. The headline against that reference point, with its condition.
3. The cause at once, in the same sentence or the next.
4. Harder cases as a ladder, one change per step; a scan is told regime by regime along its axis.
5. The weak or failed case, stated flat, with its cause.
6. Robustness checks, each opened by its question and closed by its verdict.
7. The limit of the result, last.

*Evidence.* A reference point before the headline in 13 of 17; the cause at once in every paper; a ladder in at least 9 of 17, early papers among them.

### Voice

#### 5. Let the length of a sentence follow what it carries

*Why.* Prose reads as stiff when the verb comes late under a pile of nouns, as a school essay when each fact gets a sentence, and as machine-made when lengths alternate by rule.

*How.*
- A claim with its reason, condition or consequence is one sentence: one main clause, reached early, plus one qualifier, lengthened by coordination, a parenthesis, a fronted clause or a real list. No length is a target (`references/voice.md` describes the corpus).
- A short sentence states a thesis, a verdict, a bare fact on which the argument turns, a name or a decision. Many paragraphs have none: add none for effect, and lengthen none that does such a job.
- Do not vary lengths for their own sake; four sentences of 15 to 18 words make a normal paragraph. Variation by rule shows as short, long, short while the load stays the same. Section S of the checker sets the draft's monotony index beside its value after 300 shuffles of its own sentences; when the draft lies below every shuffle, test each short sentence of the alternating paragraphs against the jobs above and join to its neighbour one that only announces or holds half a claim. If all pass, leave the text and say so.
- Bloated prose (a late verb under a pile of nouns, "is accomplished through" plus a noun of action, a passive in every sentence): put the actor and the verb first and give the rest as one reason.
- Choppy prose (short sentences inside an argument, each holding one fact): join a fact to its reason or to the next step, never two unrelated facts. A causal word ("so", "as", "because") asserts a link: add one only where the draft states the link or no other reading is possible, and list it in the report for the authors. An inventory of cuts, settings or steps becomes one or two sentences joined by commas and "and", with no causal word. Every value stays; `references/voice.md`, section 2, shows invented repairs of both kinds.

*Evidence.* Quartiles of sentence length 16, 22 and 30 words (W) and 17, 23 and 30 (F); neighbours as alike as after shuffling, or more, in 14 of 17 papers; runs of three short sentences, 0 to 4 per paper, sit almost only in roadmaps and inventories.

#### 6. Reason physically in plain words, and say plainly what failed

*Why.* A physicist's text is reasoning that the reader can check: what the particle does, how large the effect is, why a choice was made, what did not work.

*How.*
- Make the particle, the signal, the detector or the method the subject of a plain verb, and follow it to the consequence; give estimates and orders of magnitude, with how good they need to be.
- Say what failed, what was chosen empirically and what is not yet known: once, flat, with the cause.
- Keep a judgement word (somewhat, slightly, comfortably, unacceptably, reasonable) beside its ground. A text without degree words or intensifiers reads as scrubbed: add none in a polish, and name the absence in feedback. When drafting, write the comparison and its number in place of a bare praise word on the authors' own result.
- One frame carrying five results in a row is a table in prose: repair it by principle 10, and do not rotate frames to hide a list; parallel cases may keep a parallel form.
- "We" is for what the authors chose, assumed, estimated, ran or found; elsewhere the thing is the subject, and the passive serves mechanics, never hiding who decided.
- The present tells what the method does, what a figure shows and what a result is; the past, what was done once (a test beam, a training run, a failed attempt, a rule fixed before the analysis); the present perfect opens the conclusions. Do not change a tense that a draft uses consistently; the writers are not strict either.
- When drafting, state the authors' measured results in the indicative, with one hedge on an uncertain statement (other people's physics, what was not computed, the outlook) and one approximator on a rounded value. In a polish a modal on a measured value stays and is a question for the authors.

*Evidence.* Physical reasoning in 17 of 17; "order of magnitude", "of order" or O() in 12 of 17; words of failure in 14 of 17; may, might and could at 2.5 per 1,000 words in W and 0.8 in F; each habit attested early.

#### 7. Keep out the patterns that physicists do not use, and use the shared ones as they do

*Why.* These patterns are what a reader now hears as machine text; some are absent from the corpus or rare, others frequent but carrying content, and the content is the test.

*How.* Sort every suspect pattern into one of four groups.

| Group | Patterns | What to do |
|---|---|---|
| Not used | questions (one late paper); rhetorical triplets (none clear outside W_HNL); exclamation marks, contractions, direct address | Write none. In a polish, recast the sentence without them and keep its content. |
| Rare in every era, the early papers included | stacked hedges (at most one per early paper, as in "suggests that the present setup might be suitable" [A_SAC:451]); a colon that delivers the finding ("SF57 offers a low light yield: in our preliminary tests, we obtained \SI{0.15}{\pe/\MeV}" [A_SAC:169]); a last sentence that restates the paragraph (4 of about 205 early paragraphs, 3 of 34 in the letters) | Add none. In a polish keep one that carries content; propose in the report, and do not make, the removal of a second hedge on the same claim. |
| Absent from the early papers and the letters, so not certified as human practice | "not X but Y" and "not only ... but also"; a tail that comments on importance (", underscoring the importance of ...", from 2023 on); "plays a crucial role"; "It is worth noting"; "Additionally," as an opener; "Of course" and "in principle" (none before 2023); a benefit clause after every step of a procedure; an intensifier where a number is available; conclusions that open by restating the problem | Add none. For one that a draft has, take the action below. |
| Used often, with content | a participial tail; "This" plus a noun; "rather than"; signposts; colons, semicolons, parentheses; words such as "powerful" and "robust" | Apply the content tests below. |

Actions for the third group, when a draft has one:
- "Not X but Y" stays when X is a view that the draft or a cited paper holds, or when it states a real limit of scope ("Our result does not replace work by the experimental collaborations, but motivates further study." [W_MUONISO:217]); otherwise state Y alone.
- Delete "Additionally," and "It is worth noting that" and keep the sentence; for "plays a crucial role", say what the thing does.
- "Of course" stays when it grants an objection a reader would really raise, "in principle" when the obstacle follows, and a benefit clause when a reader needs it to repeat or judge the step. A tail on importance goes, or gives its consequence as a number.
- An intensifier whose number a float holds stays, and the report proposes the number. Conclusions that open by restating the problem stay in a polish and are not written when drafting.

Content tests for the fourth group:
- A participial tail states a physical consequence, a trend, a number or a specification, as in a letter: ", highlighting the rapid decrease of the production cross section with \pttwomu" [A_ETA:142-143]. Delete one that says why the fact matters, or give the consequence as a number.
- "This" plus a noun names what the previous sentence built ("This estimate"); break a chain of such openers by making the thing itself the subject.
- "Rather than" opposes two options that were really on the table; it is rare before 2023.
- "Furthermore," and "Moreover," exist in the early papers, and in A_PROC they were judged filler: add none.
- A colon introduces a list, an equation or named objects (one that delivers a finding belongs to the second group); a parenthesis holds a definition, a specification or a short honest qualifier.
- A praise word in the early papers is mostly a comparison ("more powerful than") or literal; a bare one on the authors' own result goes to the report.
- Use plain verbs (use, show, find, estimate, measure, compare): "utilize", "leverage", "facilitate", "delve" and "showcase" occur 28 times in the running text, 21 of them in the review, and "It was found that" never.
- Report a Unicode dash or typographic apostrophe in a LaTeX source (three late or middle papers, none before 2024), and change it only when asked.

*Evidence.* No exclamation mark, contraction or direct address in about 105,000 words; the other rates are in `references/voice.md`. The eras differ in authors and genre too, so a difference between them limits what the corpus can certify and does not prove machine help.

#### 8. Say each thing once, in the plain register of a paper

*Why.* A draft that repeats every qualifier and narrates how its analysis was run reads as a log or a rule book, and the argument is lost among the safeguards.

*How.*
- State a qualifier once, then use a handle (a model name, "our benchmark scenario" [W_QUIRK:300]); captions carry the confidence level and the luminosity. A condition may give way to a handle defined earlier in the same section, but the first statement of a result, the abstract and the conclusions carry it in full, and a caveat is never replaced by a handle.
- Narrate a procedure with its purpose ("To suppress top quark backgrounds, events are vetoed if" [A_IDM:95]). "Must" belongs to a cut, and each, every, always and never to real universals; a draft full of them reads as a rule book.
- A statement about how the analysis was governed that bears on the validity of a result stays once, where it applies, without the register of a log ("What never changes").
- Do not swing to the other side: a casual register, jokes, invented doubt, a dropped condition or unit and planted errors are not human voice, and none is a practice of the corpus.

*Evidence.* A condition repeated in full (seven lines of W_HNL) was judged a weakness; no paper narrates when a choice was frozen or mentions a random seed, which is silence and not a rule.

### Results

#### 9. Let a value earn its place in the prose, and read every float

*Why.* A sentence can carry one or two numbers and still argue. A paragraph that gives every case its value is a table written as text: the reader cannot compare the values, and the claim is lost among them. The float holds values better, and the prose is free to say what they mean.

*How.* When drafting, a value enters a sentence when one of five things holds; otherwise it stays in the float, and the sentence gives its sign, its rank or its trend in words. In a polish the same reasons choose which values a sentence keeps, and "What never changes" in section 4 decides which may leave.
1. The reader needs it to repeat or to judge a step (a cut or a setting, with its reason).
2. It is a headline, with its condition and the baseline or requirement it is judged against.
3. It gives the size of what a float shows, where the reading is a size: an end point, a plateau, a range or a ratio.
4. It is itself the argument, such as the price of a cut.
5. It stands in no float.

- Read every float. After the sentence that introduces it, say what to look at and give its sign or trend against the named baseline in words, with its cause: that is what every float needs. Take at most one or two values from it, and often none (96 of 142 floats in the corpus give the prose no number); the headline needs its size. The pointer may come first ("Figure N shows X", "X is shown in Fig. N") or last, after the claim; a pointer with no reading is the fault to avoid.
- Build a reading only from what the draft states. From a table you may state the sign or the rank that its cells show, marked in the report as a reading to check; from a plot use only what the text or the caption says, and otherwise ask.
- A trend sentence in the corpus names the regime, uses a plain verb (falls, merges, remains, struggles) and gives the cause. These are its parts, in no fixed order and not all in each sentence. A word of size (somewhat, not quite) is the authors' judgement: keep theirs and add none.
- Read a table as a whole in one sentence: the sign of every comparison and the largest gap, or the dominant row, or one rounded value per regime, or the single row that is the result.
- End on the mechanism or on the number. Give a mechanism only if the draft gives one, and at the strength the draft gives it: "We attribute this to" does not become "because". A closing moral ("This highlights the importance of constraining the background model uncertainty in the signal region." [W_TIME:455]) is rare in the early papers and three to four times as frequent from 2023 on, the letters included (principle 7): add none.

*Evidence.* Of 142 floats, 31 give the prose one or two numbers and 15 three or more; about six in ten of the 239 results paragraphs carry at most two quoted values. How many result numbers a paper states follows from how many results it has and whether it has tables (W_TRIBOSON, without tables, states 43); it is not a budget.

*Examples.* A table of 32 cells in one sentence: "SAVAE performs better (a lower W-distance) for all training and interpolated geometries evaluated compared to GAAM, in some cases by two orders of magnitude." [W_CALOSIM:390] The fault: "Limits as a function of the $T$ mass are shown in Figure~\ref{fig:xs_limit_summary}." [W_TOP:281] is all that the text says of that paper's headline figure.

#### 10. Repair a number list, and do not strip the prose bare

*Why.* Values recited in one repeated frame hide the claim, because the reader cannot compare what the sentences list. The opposite fault, an adjective standing for a table, leaves a claim that nobody can check. The repair has to avoid both.

*How.*
- Recognise the list: a results paragraph that walks through models, bins or channels in one repeated frame and gives each its value. Reread a results paragraph with six or more quoted values, more than five per 100 words, or two or more values that carry an uncertainty; section E(a) of the checker lists them. This selects a paragraph for rereading and sets no limit: a paragraph of cuts or scan settings may rightly hold a dozen values.
- List every value and where else it stands: a table and its row or a caption, with the same digits and uncertainty; a figure that prints it; or nowhere.
- Keep in the sentences the headline, the baseline or requirement it is judged against, and the values a reader needs for the size of the result. The others may leave the sentence, or be said in words at a coarser precision, under the cases of "What never changes" (section 4); a value that stands nowhere else stays unless an exception there applies.
- For each value taken out, keep its claim in words at the same strength: a clear effect keeps the plain indicative ("at every energy", "more than doubles"), a marginal one keeps its hedge ("consistent with zero", "within statistical uncertainties"). A word of size that you work out from the draft's values goes into the report with its arithmetic.
- When the wording of a claim does not survive its own uncertainties (two values said to differ whose uncertainties overlap), leave both values with their uncertainties in the sentence and ask.
- State the shared condition once at the head of the paragraph, and close on the mechanism if the draft gives one.
- Avoid the opposite fault, the claim that cannot be checked: an adjective standing for a table ("and are quite poor" [W_NONHELICAL:268]), a gain that is never sized. One test covers both faults: for each result that the passage claims, can a reader say without the float how large it is and against what? If that needs the table, add the value that the draft's table holds; if the paragraph says it eight times, leave seven to the table.

*Evidence.* A results paragraph with six or more values is in the top 15% of the corpus (36 of 239), and most such paragraphs hold scan coordinates and conditions; two or more values with an uncertainty stand in 8 of about 1,030 paragraphs.

*Invented example* (a made-up test of a silicon timing sensor; no number is real; Table 3 of the made-up draft lists the five resolutions with their uncertainties, and none of them is a headline of the made-up paper). Before: "Table 3 lists the time resolution at five bias voltages, all at -30 °C. At 100 V it is (58.4 ± 1.5) ps, at 150 V (47.3 ± 1.2) ps, at 200 V (41.8 ± 1.1) ps, at 250 V (35.6 ± 0.9) ps and at 300 V (31.2 ± 0.8) ps. The requirement of 50 ps is therefore met from 150 V on and missed at 100 V. The resolution improves with voltage because the gain of the multiplication layer rises." After: "At -30 °C the sensor meets the 50 ps requirement from a bias of 150 V on and misses it at 100 V; see Table 3. Its time resolution improves from 58.4 ps at 100 V to 31.2 ps at 300 V, because the gain of the multiplication layer rises with voltage." This is case 1 of "What never changes": the three resolutions that leave the sentence, with their voltages, and the uncertainties of the two that stay, stand in Table 3, and the report lists each under "Moved and removed" with its row. The temperature and the requirement stand only in the text and keep their exact form. The after states no fact that the before lacks; it puts the verdict first and the cause beside the trend. The number-list repair in `references/results-and-figures.md` shows more examples.

#### 11. Word uncertainties, comparisons, the headline and captions as the corpus does

*Why.* A value with its uncertainty is something to look up; what the reader needs from the sentence is what the uncertainty decides. A headline that changes form makes the reader wonder whether there are two results.

*How.*
- Carry in the prose what the uncertainty decides: a verdict ("consistent with zero", "within statistical uncertainties") or a floor ("in excess of 5 standard deviations"). Where a value with its uncertainty stands in a sentence (a measured headline, or a value that stands only there), let the same sentence say what the uncertainty decides.
- Show a difference as two values side by side, the baseline second, as a factor with its direction and its baseline, or as a relative change with both end points; the uncertainties stay in the floats and the verdict goes into the sentence. One exception: a paired difference whose uncertainty cannot be derived from the two values (the same events resampled for both methods, correlated seeds) may be printed with its own uncertainty, once, with what that uncertainty decides in the same sentence. The corpus has no such case, so no practice can be cited for it.
- Give one ratio either as a factor or as a percentage, never both, and do not call a percentage a factor.
- Choose how the headline is told and hold it: the same value in the abstract, the results and the conclusions, or words at both ends and the numbers in the body only. A headline rounded the same way in the abstract and the conclusions while the results give the full value is one form, not a drift (judgement). Every other number appears once, and the conclusions hold no new result number.
- Write captions that describe: a noun phrase for what is plotted, the conditions, the key after each noun it decodes, the panel map, and where useful a reading rule or a limit of what is drawn. Add no result to a caption. A result that a draft's caption states stays there, and the report proposes moving it into the text; when the user asks for captions without results, it moves into the text after the pointer with the same statement and digits, and the report lists the move. In the F-own profile it stays. A statement made in both the text and a caption keeps both copies unless the authors agree to drop one.

*Evidence.* A value with an uncertainty occurs 34 times in the running text of the corpus, and 11 of 17 papers have none; no paper uses "percentage points"; a percentage called "a factor" (two papers) and a headline that changes form (six W papers) are slips; results stand in captions systematically in two papers (W_HNL, A_SAC).

*Examples.* "data-to-simulation ratio, $+0.088 \pm 0.077$, is consistent with zero." [W_CHARM:391] A reading rule in a caption: "Narrower curves indicate more precise measurements having accounted for systematic and statistical uncertainties." [W_UNCERT:316]

## 3. Where writers differ

Where the profiles differ, the skill does not average them. Choose the profile from the request: F-own when the user asks for Andre Frankenthal's style or writes with him outside a collaboration; F-CMS for a collaboration letter, where the collaboration's rules decide (passive abstracts, "we" rare, turns with "but" inside the sentence); W for the style of Whiteson's group or a paper with that group; otherwise the default, a paper by a few authors in a Physical Review journal. For a paper of another genre written with him, take his wording (lexicon, verdicts, entry to a figure, captions) from F-own and the abstract, roadmap, yardstick and conclusions from the genre. A thesis chapter follows the core; the corpus holds no thesis, so its length, detail and chapter roadmaps follow the university and the advisor. Journal and collaboration conventions win over every profile.

| Point | W (proposals, ML methods) | F-own (A_SAC, A_PROC) | Default |
|---|---|---|---|
| Entry to a figure | pointer, then reading, or (W_CHARM, W_TRIBOSON) the claim, then "; see Fig. N" | the float or the plotted thing as subject, then one or two numbers read | pointer, then reading; "X is shown in Fig. N" fits every profile |
| Turns | "However," opens the sentence | inside the sentence; "Nevertheless," plus the verdict after a caveat | keep the draft's connectors; add one only where the two sentences already state the turn in so many words, a concessive one only by the test in `references/profiles.md` |
| "We" and the passive | "we" often, for choices, studies and findings | "we" in A_SAC and both abstracts, rare in A_PROC | "we" for choices, studies and findings, also in the abstract; the passive for mechanics |
| Results in captions | none in ten papers; systematic in W_HNL | A_SAC in 5 of 20 captions | none (principle 11); in the F-own profile keep one the draft has |

`references/profiles.md` compares the profiles on the other points (abstract, roadmap, conclusions, what a result is judged against), with the default for each, Frankenthal's lexicon and measured rates that describe the papers: do not edit a text toward a column. The default also asks no question in the introduction and puts semicolons only between parallel clauses or list items.

## 4. How to work

### Decide the task first

Settle the task (polish, draft from notes, feedback, restructuring), its depth (next section), the profile (section 3) and the venue first.

- Given one part of a paper, first read the abstract, the conclusions and every table and caption that the part cites, for the yardstick, the name of the baseline, the headline and where each value also stands. If they are not available, ask, and until then treat every value as standing only in the text.
- When the user names a fault ("it lists numbers", "it sounds like a machine"), test the passage for it with the tests of this skill. If they do not find it, say in the report what they find and repair that; do not remove values that have earned their place to satisfy the wording of the request.

### How far a polish goes

A polish has two depths, and the request decides which.

- **Light edit**, the default for a bare "polish", "improve" or "make this read better". Sentences may be reworded, split or joined, and may move inside their subsection. A sentence that introduces or reads a float may be added, built only from what the draft states. Values stay in the prose, and a number list is proposed for repair in the report. No sentence is cut and no table row is added.
- **Full polish**, for requests such as "make it read as a physicist wrote it", "stop listing numbers" or "it sounds like a machine". Inside each subsection, paragraphs and sentences may be reordered, a passage may be rewritten result-first, sentences that only announce, restate or evaluate may be merged or cut (the voice pass below says which), and values may leave the prose under "What never changes". At this depth an edit that leaves in place the faults that the request names, or that the passes find, has not done the job; equally, a sentence that is already good stays as it is.

At both depths, headings, floats, the order of sections and subsections, and every statement of substance stay. Every moved, merged or deleted sentence is listed in the report. Restructuring across subsections is proposed in the report and carried out only when the user asks for it. Change a sentence only for a reason you can name: it lists values that a float holds, it only announces, restates or evaluates, it holds a pattern that principle 7 says to change, it is written in the register of a log or a rule book, it repeats a frame or a qualifier, it belongs to a run of short sentences inside an argument, its verb comes late, or its paragraph does not show what it is for. A sentence with none of these stays word for word. Return about the draft's length, and say in the report when added float readings lengthened it.

### What never changes

These hold in every task and at both depths, because the authors have checked the content and an error that an editor introduces is one that nobody will look for. The reference files refer to this section for numbers and for statements about how the analysis was governed.

**Numbers.**
- The value of a number never changes. No digit, unit, uncertainty or sign of a value that stays in the text is altered, and no number is printed that the draft lacks (a difference or a ratio that you worked out, a value read off a plot). The headline values keep their exact form, uncertainty included, in every place where the draft prints them.
- Case 1, a value that a table, a figure or a caption of the draft also holds: a table cell or a caption with the same digits and uncertainty, or a figure that prints the value. It may leave a sentence, or be said in words at a coarser precision ("about nine points", "roughly half"), when the sentence does not need its digits. The claim keeps its strength, and the report lists each such case with the place where the exact value stands (for a figure, name it: the checker cannot read figures and prints such a value as no longer printed). In the same way, the uncertainty of a value that stays in a sentence may be left to a float that gives the same value with the same uncertainty. Case 1 does not apply to a headline value.
- Case 2, a value that stands only in the running text. It stays in its exact form, with two exceptions. (a) The authors agree to give it a home in a table: add the row, then treat the value as in case 1. (b) The user has asked for fewer exact numbers in the text ("stop listing numbers" is such a request) and the digits carry nothing for the claim (the precision is finer than the uncertainty, or the argument needs only the size): the value may then be said in words, and the report marks it "no longer printed exactly anywhere" so that the authors can restore it.
- Never: a value deleted without a trace in the report; a rounding that changes a verdict (a difference that was "more than twice its uncertainty" is still said to be so, and a resolution of 49.6 ps beside a requirement of 50 ps does not become "about 50 ps"); a paired difference, or its uncertainty, removed when the values printed beside it cannot rebuild its verdict (principle 11); an invented value; a changed table cell.

**Notation and terms.** A citation key, a label, an equation, a macro or any other LaTeX command stays as it is. A defined technical term is not swapped for a synonym, and variants of a term are not unified without being listed in the report.

**Claims.**
- The strength of a claim. A hedge ("about", "could", "is expected to") is part of the claim, and so is a praise word or "significantly" on the authors' own result: propose its removal in the report and leave it in the text. An explanation that the authors offer as their reading ("We attribute this to") stays at that level.
- The scope and the subject of a claim: a statement about one case stays about that case, and about the same thing or person.
- The place of a caveat beside the number or the claim that it limits; no paragraph break falls between them.
- Nothing is invented: no number, baseline, requirement, reason, mechanism, citation, estimate or statement of what still holds. Where the style needs something that the material lacks, ask, or leave a visible placeholder such as [baseline?].
- A number that looks wrong, and two numbers or two statements that disagree, are reported and left as they are.

**Statements about how the analysis was governed.** The corpus papers do not narrate when a choice was frozen or who recorded what, and none mentions a random seed; that is silence, not a rule against such statements. A statement that bears on the validity of a result is part of the physics and is kept: a blinded or frozen test set, comparisons and criteria fixed before the test data were seen, a departure from that plan, a choice made on data that the result also uses. It stands once, where it applies, in plain words, as what was done and why, with the outcome before the criterion ("leads by X, where Y was required"), and in the past tense, like every decision taken before the test data were seen. What goes is the register of a log or a rule book: the same fact of freezing repeated at every result, a rule given a sentence of its own before each outcome, "we recorded", "as written", lists of thresholds that outnumber the results.

**Conventions and clarity.** The journal's and the collaboration's rules win over personal style (`references/journal-style-aps.md` for the Physical Review journals). The principles of this skill describe what made these papers clear: when one of them would make a passage less clear, keep the passage clear and say why in the report.

### Polishing: three passes, then the inventory

Keep an untouched copy of the input and, for a draft longer than about a page, run the checker (section 7) to see which passages it lists. Then work in this order. A sentence in a paragraph that will move is not worth polishing, and a results sentence cannot be worded before it is settled which numbers it keeps.

1. **Architecture pass.** Write a reverse outline (the role of each paragraph and its first words). Check that the yardstick is defined before the first result, that each section opens and closes as in principle 2, that every reason stands with its choice, that the settings are gathered, that every float is introduced and read, that the results passage has the parts of principle 4, and that each caveat stands once. Compare the headline in the abstract, the results and the conclusions.
2. **Results pass.** List the values of each results paragraph and where else each stands. Choose the headline and the baseline or requirement it is judged against. Give each float a reading built from what the draft states. Recompute every derived statement (a difference, a ratio, "one third", "N times its uncertainty") from the values in the floats, and report one that does not follow or one value that stands for two quantities. Repair number lists as far as the depth allows (principle 10), and check the form of every comparison (principle 11).
3. **Voice pass.** For each paragraph, say in one line what it is for, and restate its content for yourself in two or three plain sentences, as you would explain it to a colleague. A phrase of the draft with no counterpart in that restatement is a candidate to cut; a reason that the restatement needed and the draft lacks is a question for the authors. Merge into its neighbour a sentence that only announces, restates or evaluates (a generic lesson on why something matters), or in a full polish cut it, and list it in the report; a hand-off at the end of a section, a plan sentence at the head of a section with three or more parts, a verdict, and a sentence that says what a result implies for the experiment or the next step are not such sentences. Let length follow load (principle 5), run the audit of principle 7, and shorten what principle 8 names.
4. **Inventory and reread.** Run `python3 -I -B scripts/paper_check.py --diff OLD.tex NEW.tex` and account for every line it prints: each value that left its place, changed or moved (one marked "NO LONGER PRINTED EXACTLY ANYWHERE" is undone unless the report names it as exception 2(b) or as a value that a figure prints), each table cell, citation, label, formula and hedge word, and each sentence that changed, moved, was cut, joined, deleted or added. Then reread each rewritten sentence against its source for drift in who did what, in the scope, in the direction of an effect and in the condition, and for the faults that result-first rewriting and moved values bring:
   - a paired difference keeps its own uncertainty when the values beside it cannot rebuild its verdict;
   - "unchanged", "the same" and "identical" join only identical values; otherwise write "nearly unchanged" or give both values;
   - after any move, each pronoun, each "this" or "these" plus noun and each pointer to a float still finds its referent;
   - a statement about one case stays about that case and keeps its subject;
   - a disclosure of the order in which things were done stays attached to the result it qualifies;
   - when a requirement is relative (A must fall less than B) and the text does not state B's outcome, the requirements come first and the outcome after;
   - a rule fixed before the analysis is told in the past tense;
   - two neighbouring passages do not open on the same long phrase: vary where it sits, not what it says.

   `references/editing-and-reporting.md` explains each of these.

Stop rules. Leave alone a sentence that already works. Do not move any count toward a corpus median, do not choose between two wordings by a statistic, and never report a statistic as a result of the polish. When you polish one part of a paper, do not change there a form that the rest of the paper also uses (a defined term, an abbreviation, a spelling); if such a form ought to change, propose the change for the whole paper in the report.

The checker's path is relative to this skill's folder, and it reads LaTeX only: save pasted text as a `.tex` file in a scratch directory, or compare the lists by hand. In a repository, write the new version beside the authors' file unless they asked you to overwrite it, so that `--diff` has both.

### Drafting from notes

1. Collect the purpose in one sentence, the yardstick, the headline numbers with conditions and uncertainties, the floats and what each is to show, and the choices with their reasons, what failed and the limits. Ask for what is missing, or leave a named placeholder.
2. Decide the tables first: values compared across cases go into a table, which you draft or describe, and the paragraph reads it.
3. Outline by dependence (principle 1) and the results by the parts of principle 4; draft the abstract and introduction from the orders of jobs (section 5), then the sections, the captions, and the conclusions with the headline of the abstract. For a single section, steps 1, 2 and 4 apply.
4. Check the draft against the notes: every number, unit and hedge of the draft is in the notes, and every number of the notes is in the text, a float or the report (as left out). Then run the three passes and the checker.

A verdict that follows by arithmetic from two numbers of the notes (a value against a stated requirement or baseline) is written and listed in the report with the arithmetic; one that needs a judgement (agreement, significance) is asked. Return LaTeX unless the user names another format. From notes in Chinese, write the English directly in the patterns of this skill, not sentence by sentence; keep every symbol, number and unit and the certainty of each statement, explain and ask in Chinese, and check the traps that `references/editing-and-reporting.md` lists (一倍, 提高了 against 提高到, 以上 and 以下, 好于, 显著).

### Giving feedback

Diagnose, and rewrite only when asked. Check in the order of the passes and report by importance: three to six points, each with the passage, what the reader loses and the repair; then what works and should stay; then the questions a referee would ask. The report headings below are for edited text. A departure from a habit of the corpus is a fault only when you can say what the reader loses. Check a figure's design and caption against `references/results-and-figures.md`.

### What to report back

Return what the user asked for, in the order and format asked. By default return the text first, in the format of the input and ready to paste, then the report in the user's language, in plain words, without this skill's shorthand. "Moved and removed" and "Inventory" are complete compact lists; "Changes" and "Questions" are short.

1. **Changes**: the main ones, one line each.
2. **Moved and removed**: every sentence moved, merged or cut (a cut one quoted, with the reason); every value that left a sentence or was said in words, with where the exact value stands or "no longer printed exactly anywhere"; every caveat that changed place; every causal word added between sentences.
3. **Inventory**: identical, or each difference with its reason.
4. **Questions for the authors**: a choice without a reason; a number without a condition, baseline or uncertainty; a requirement without its outcome; a caveat without what still holds; numbers or statements that disagree; each verdict or word of size worked out by arithmetic; then the questions a referee would ask first.
5. **Proposed, not done**: restructuring across subsections, new table rows, a number list left for a full polish, praise words to remove, changes of form for the whole paper.
6. **Conventions**: each point where the journal or the collaboration overruled the profile; for an APS paper whose claims you drafted or revised, the reminder that substantive use of AI must be declared.

## 5. Orders of jobs

Each part of a paper has jobs to do in a usual order. The variants below are real; none is a template to fill in, and a draft that already does the jobs in another order is left as it is.

**Abstract.** Jobs: the context or the object; what the usual approach assumes or cannot do; what was done and with what; the result against its baseline or requirement, with its condition; what follows. W_TIME is a funnel that turns on a gap: the field, the assumption of the usual searches, "However," and the handle that the assumption leaves unused, then "In this paper, we" with the headline as a factor. A_SAC puts the object first: the experiment, "We report here on" the measurements, the requirement as a number, "We find" the four results, one proposal. W_UNCERT states a thesis without numbers and keeps the numbers for the body.

**Introduction.** Jobs, in turn: the territory; how the usual approach works; the gap; why it can be closed now; the contribution; where the profile has them, a preview of the result and a roadmap. The gap is one plain sentence that closes its paragraph: "However, the fitting problem has received significantly less attention." [W_TRACK:141] In W_MUONISO each paragraph opens on the last idea of the one before, so that "The limitation is that data are not labeled as prompt or not-prompt" [W_MUONISO:54] is answered by "We propose to overcome this limitation with {\it weakly supervised} learning." [W_MUONISO:56] A_SAC ends on six requirements in place of a roadmap. A roadmap that is kept has to agree with the headings; at least four W roadmaps do not.

**Results paragraph.** A results paragraph does some of these jobs, seldom all: the pointer; what to look at; the trend; a value where the reading is a size; the cause; what it decides. A_SAC points first and then reads, with one number introduced by "we find" and the caveat with its mechanism; W_CHARM gives the finding and then "; see Fig. N"; W_TIME reads a scan regime by regime, each with its mechanism; W_CALOSIM reads a whole table in one sentence and puts no cell in the prose.

**Caption.** Jobs: what is plotted, as a noun phrase; the conditions; the key after each noun; the panel map; a reading rule or a limit of what is drawn. A_PROC writes one phrase and one sentence; the letters define every symbol and panel.

**Conclusions.** Jobs: what was done; the headline in the form of the abstract; where the profile has it, the principal limitation and whether the result survives it; one wider use or a concession; a concrete next step or the scope. A_SAC opens "We have characterized the performance of a prototype of the Small-Angle Calorimeter in the PADME experiment" [A_SAC:451] and repeats the four numbers of its abstract; W_CHARM names its limit: "Our conclusions are quantitatively sensitive to these assumptions, but survive under the variations we explore." [W_CHARM:326] The first sentence says what was done in 10 of 16 conclusions, among them all early papers and both letters; an opening that restates the problem occurs only from 2024 on. An outlook has to be concrete: in a commented-out draft of one W paper, a comment macro with the senior author's initials answers a vague future-work phrase with "\dw{such as?}" [W_CALOSIM:407].

## 6. Checklist before returning text

A "no" is repaired within the limits of the task or listed in the report; it is no reason to rewrite a passage that reads well.

1. Can the paper's claim and its yardstick be said in one sentence, and do the abstract, the purpose sentence and the conclusions say it in one form?
2. Is the yardstick defined before the first result value, under one name?
3. Does each section open on its purpose, a bridge or its object, and end on a verdict, a caveat or a hand-off, with no recap and no moral?
4. Does every choice carry its reason in its sentence, with the settings gathered so that none stands between a claim and its evidence?
5. Does each caveat stand in full once, where the assumption is made?
6. Does the results passage give a reference point before the headline, the cause at once and the failed case flat?
7. Is every float introduced and read, in order, and is every appendix cited with its verdict?
8. Does every value in the prose earn its place (principle 9), and is every value that left a sentence listed with the place where it still stands?
9. For each result that a passage claims, can a reader say without the float how large it is and against what?
10. Where a value with its uncertainty stands in a sentence, is it a headline or a text-only value, and does the sentence say what the uncertainty decides? Is each difference shown as two values or a factor, or, when paired, with its own uncertainty?
11. Do the captions describe what is plotted and how to read it, and does the text carry every result?
12. Does the length of each sentence follow from what it carries, with no run of short sentences inside an argument, no late verb and no lengths varied for their own sake?
13. Is the text free of the patterns that the corpus does not use, and does every pattern of the other groups pass its test?
14. Is each qualifier said once, and is each statement about how the analysis was governed made once, where it applies, without the register of a log?
15. After every rewrite and move, does each pronoun and pointer find its referent, do words of identity join only identical values, and does each statement keep its scope, its subject and its tense?
16. Is the inventory accounted for, is nothing invented, is every move and cut in the report, and were the journal's or the collaboration's conventions followed?

## 7. Bundled resources

This file is enough for a paragraph-level edit. For a polish of one section, read also `references/editing-and-reporting.md`, and when the section reports results, the number-list repair and the results pass of `references/results-and-figures.md`; where a pass is described in two files, `references/editing-and-reporting.md` decides. Open the others only to settle a named point: `references/architecture.md` (outlines, introductions, structure), `references/voice.md` (stiff, choppy or machine-sounding text), `references/profiles.md` (a named writer, a collaboration letter), `references/journal-style-aps.md` (Physical Review style), `references/corpus-and-measurements.md` (tags, counts, slips of the corpus).

`scripts/paper_check.py` (version 1.1) measures a LaTeX draft and lists passages for a second look; run `python3 -I -B scripts/paper_check.py main.tex` on a draft longer than about a page (it follows `\input`). Its report: S, the draft beside the corpus ranges and its monotony index beside the value after 300 shuffles; A, the running text as read; B, quoted values; C, rhythm; D, patterns; E, passages to reread (number lists in E(a), the register of a log in E(g)); F, headline numbers; H, acronyms, references to floats, captions, term variants and the share of passives. `python3 -I -B scripts/paper_check.py --diff OLD.tex NEW.tex` prints G: G1 every value that left its place, changed or moved, with a status such as "still in a table or caption" or "NO LONGER PRINTED EXACTLY ANYWHERE"; G2 table cells; G3 citation keys, labels and formulas; G4 hedge words; G5 words per section; G6 every changed, moved, cut, joined, deleted or added sentence, old above new. The exit code is 0. The checker judges nothing: a flag asks for a second reading, a value inside a corpus range proves nothing, and figures are not read. `scripts/README.md` gives all options and the counting rules.
