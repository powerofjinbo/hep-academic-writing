# Editing and reporting: the working procedures

Read this file before you polish a section or a whole draft, restructure a paper, draft from notes, give feedback, or write the report that goes back with an edited text. It holds the kinds of task and how far each may go, the rules that never change as they apply in practice, the inventory and the reread for drift, the three passes with their order and their stop rules, when a value may leave a sentence, restructuring, drafting from notes (also notes in Chinese), feedback, the report format and the questions a referee would ask.

`SKILL.md` states the rules that bind every task, in its sections "How far a polish goes" and "What never changes"; this file says how to apply them and does not repeat them in full. The three passes are also described, with their background, in `architecture.md`, `results-and-figures.md` and `voice.md`. Where a step here differs from those files, this file decides.

**Evidence.** The procedures come from the two skills that this one replaces, from the reading of seventeen papers (`corpus-and-measurements.md` lists them) and from applying the skill to drafts. Counts are given where a step rests on one. A step marked "judgement" rests on practice with drafts and on no count. Quotes are verbatim LaTeX, cited [TAG:line]. Examples marked "invented" use made-up studies and numbers.

## 1. Kinds of task, and how far each may go

Decide which task you were given, and at which depth, before the first edit. A bare "polish", "improve" or "make this read better" asks for a light edit. "Make it read as a physicist wrote it", "stop listing numbers", "it sounds like a machine" and requests like them ask for a full polish.

| Task | Typical request | You may | You may not |
|---|---|---|---|
| Light edit (the default) | "polish this section" | reword, split or join sentences; move a sentence inside its subsection; add a sentence that introduces or reads a float, built only from what the draft states; propose a number-list repair in the report | cut a sentence; take a value out of the prose; reorder paragraphs; add a table row; move material across subsections; add, remove or reorder sections, headings or floats |
| Full polish | "make it read as a physicist wrote it", "stop listing numbers" | all of the above; reorder paragraphs and sentences inside a subsection; rewrite a passage result-first; merge or cut a sentence that only announces, restates or evaluates; let values leave the prose under "What never changes" | move material across subsections; change headings, floats or the order of sections and subsections; drop a statement of substance |
| Restructuring | "it has no story", "reorganise the paper" | propose an outline; after the user agrees, move material across sections and merge or split sections | change what the paper claims |
| Drafting from notes | notes, slides or results to be written up | write new text from the user's material | supply what the material lacks |
| Feedback | "what do you think of this draft" | diagnose and suggest repairs | rewrite, unless asked |

The limits exist because every rewrite can change a technical statement and because the authors will read the result against their own draft. A move inside a subsection is easy for them to check; a paper rearranged without warning is not. One measured case shows how light an author's own edit can be: when Frankenthal reprinted A_SAC as a thesis chapter two years later, 145 of 215 sentences stayed word for word and none was restructured (count by the earlier skill andre-paper-writing, on a thesis that this corpus does not hold).

The full polish exists because a light edit cannot cure a passage whose fault is its order or its register: changing a few sentences leaves such a passage reading as before (judgement). At the full depth the measure of the work is whether the faults that the request names, or that the passes find, are gone; an edit that leaves them in place has not done the job. The measure is not the number of sentences changed: a sentence that is already good stays word for word at either depth, and every sentence that moved, was merged or was cut is listed in the report.

When the user names a fault that the tests of this skill do not find (a passage called "a list of numbers" that has no paragraph with many values), say in the report what the tests find instead and repair that. Do not remove values that have earned their place to satisfy the wording of the request.

## 2. What never changes, in practice

`SKILL.md`, "What never changes", gives the rules: the value of a number, with the two cases in which a value may leave a sentence (section 5 below applies them); notation and defined terms; the strength, scope and subject of a claim; the place of a caveat; nothing invented; statements about how the analysis was governed; conventions. What they mean in practice:

- **Strength.** A hedge is part of the claim, and so is the verb. Invented example: "a time resolution of about 40 ps, which could be sufficient for the 50 ps requirement" must not become "a time resolution of 40 ps, comfortably meeting the 50 ps requirement"; three things changed there (the approximator, the modal, the verdict), and each is a claim the authors did not make.
- **Scope.** Invented example: "these two searches did not use the vertex time" must not become a statement about searches in general, and one architecture that failed does not make a class of methods prone to failure.
- **Praise words on the authors' own result.** "Excellent", "state-of-the-art" and "significantly" before a measured difference are claims. Propose the removal in the report and leave the word in the text, unless the user asked for such removals.
- **Caveats.** Each caveat, exclusion and condition stays beside the number or the claim that it limits: in the same sentence, paragraph or caption. A paragraph break is never placed between a number and its caveat, its control or its reference value.
- **Defined terms.** A term that the draft defines is not replaced by a synonym, and two variants of one term are not unified silently: list them in the report and let the authors choose.
- **Placeholders.** Where the style needs something that the material lacks, ask, or leave a visible placeholder with a name of its own, such as [baseline: without the timing cut?]. An explanation that the authors offer as their reading stays at that level ("We attribute this to ...", "This is consistent with ..."); it does not become "This is because ...".
- **Doubt.** A claim that you doubt stays in the text and is flagged in the report. Do not correct it silently. Two numbers or two statements that disagree (two sections that say different things about which cut was fixed in advance) are reported and left.

**Statements about how the analysis was governed.** The rule in `SKILL.md` keeps a statement that bears on the validity of a result and removes the register of a log around it. Invented example (a made-up comparison of two jet taggers). Before: "The comparison between the two taggers was fixed before the test sample was used. As recorded in the analysis plan, the criterion is a lead of at least 2 points. The new tagger leads by 3.1 points. This criterion was fixed in advance." After: "The new tagger leads by 3.1 points, where a lead of 2 points was required; the comparison and its criterion were fixed before the test sample was used." The fact of freezing is said once, in the past tense, with the outcome before the criterion; "as recorded in the analysis plan" and the repetition go; both values keep their exact form. A paragraph in which such statements fill more space than the results they govern is a candidate for a table of criterion and outcome, or for an appendix that the text cites with its verdict; propose either in the report.

## 3. The inventory and the reread for drift

Take the inventory before the first edit and compare it after the last one. It is what makes the promise of "What never changes" checkable.

**Before.** Keep an untouched copy of the input. List every number with its unit and uncertainty and the place where it stands (text, caption, table or figure); every hedge ("about", "roughly", "could", "may", "is expected to"); every citation key, label, macro and displayed equation; and every caveat together with the number or the claim it limits. For a LaTeX draft the checker makes the mechanical part of this list.

**After.** Run `python3 -I -B scripts/paper_check.py --diff OLD.tex NEW.tex` (the path is relative to this skill's folder) and account for every line it prints. The checker treats a value with its sign, its uncertainty, its percent sign, its power of ten and its unit as one item, and gives each value of the old text a status:

- "removed here; still in the running text": the value moved within the text; check that it stands beside the claim it serves.
- "still in a table or caption" (the same numeral with the same uncertainty), or "at a finer rounding": case 1 of "What never changes"; the report names the table and row or the caption.
- "NO LONGER PRINTED EXACTLY ANYWHERE": undo the change, unless it is exception 2(b) (the user asked for fewer exact numbers) or a value that a figure prints; the report names it either way. The checker cannot read figures, so it prints a value moved into a figure with this status. A table cell that holds the same numeral with another uncertainty is printed as a hint and never counts as a match: check whether it is the same quantity.
- "changed in its sentence": a rounding, a dropped uncertainty, a changed digit or sign. A dropped uncertainty is allowed only when a float gives the same value with that uncertainty (case 1); every other change is an error to undo.

Every changed table cell (G2), citation key, label or formula (G3) and hedge or verdict word (G4) is either an intended change that goes into the report or an error to undo. There is no third kind. G6 lists every sentence that changed, moved, was cut, joined, deleted or added, old above new; it is the list for the reread below.

**The reread for drift.** The checker compares strings and counts. It cannot see a claim whose words changed while its numbers stayed. Reread each rewritten sentence against its source and ask four questions: who did what; what the statement covers; in which direction the effect goes; under which condition and on which sample. Start with the sentences you merged, split or moved, because that is where drift enters.

Result-first rewriting and moved values bring eight faults of their own. Each was found by an independent check of a polish made with this skill, and each is a general hazard.

1. **A paired difference said in words.** When two methods run on the same events, or on paired seeds, the uncertainty of their difference is smaller than the two quoted uncertainties combined in quadrature, because shared fluctuations cancel. A difference said in words as "about one point, more than twice its uncertainty" then reads as wrong to a reader who combines the two printed uncertainties. Invented example: two taggers on the same test events reach (91.4 ± 0.6)% and (90.2 ± 0.6)%, and the paired difference is (1.2 ± 0.3) points; the reader who combines 0.6 and 0.6 gets 0.85 and a lead of 1.4 times its uncertainty, not four times. When the verdict on a difference cannot be rebuilt from the values printed beside it, keep the difference with its own uncertainty, once, with the verdict in the same sentence (`SKILL.md`, principle 11).
2. **Words of identity.** A rewording that says "unchanged", "the same" or "identical" for a value that differs in its last digit from the one in a table makes a claim that the table contradicts. Use these words only for identical values; otherwise write "nearly unchanged" or give both values.
3. **Referents left behind.** Reordering can leave "this check" after the sentence that introduced the check has moved below it, "the lead in Table N" when that table holds several leads, or "Its" after a new clause with another subject. After any move, reread each pronoun, each "this" or "these" plus noun and each pointer to a float in its new place, and name the thing where the referent is no longer the nearest candidate.
4. **One case turned into a rule.** A sentence that reports what was done in one case must not become a general rule. Invented example: "for one training no cut met the limit, so we took the loosest one" must not become "where no cut meets the limit, we take the loosest one", which states a procedure the authors may not have applied elsewhere, and which has lost the training it was about. Rewording keeps the scope (one case stays one case) and who or what the statement is about.
5. **A disclosure torn from its result.** Splitting a relative clause off as a sentence of its own produces a bare log entry. Invented example: "For two trainings, the threshold was set after the first look at the test sample." standing alone loses its point, and its subject may seem to differ from a neighbouring "two of them". A disclosure of the order in which things were done stays attached to the result it qualifies.
6. **A relative requirement.** Result-first rewriting does not fit every requirement. When the requirement is relative (A must fall less than B) and the text does not state B's outcome, an outcome-first sentence would state an outcome that the authors did not state. Give the requirements first and then the outcome that the text gives.
7. **The tense of a rule fixed beforehand.** A rule fixed before the analysis is told in the past tense ("the criteria were fixed", "we required"), like every other decision taken before the test data were seen. The present ("the rules set", "we fix") makes it read as a standing rule of the paper.
8. **A template opening.** Two consecutive passages that open on the same long phrase (invented: "Before the test sample was first used, we fixed ...") read as a form being filled in. Vary where the phrase sits, for example as a clause after the result in the second passage, and not what it says.

**Place a value beside the one it is compared with.** When a value is compared with another that stands paragraphs away, the comparison is easier when the two stand side by side. In a full polish move one beside the other inside the subsection; in a light edit, or across subsections, propose the move (judgement).

**Caveat ledger.** Go through the list of caveats once more: each one still stands beside its number, and none has been written out in full a second time.

## 4. The three passes

Work in this order: architecture, results, voice. A sentence in a paragraph that will move is not worth polishing, and a results sentence cannot be worded before it is settled which numbers it keeps, so the results pass comes before the voice pass. Each pass ends on a stop rule, and the inventory of section 3 follows the third. At both depths headings, floats and the order of sections and subsections stay.

### 4.1 The architecture pass

1. **Reverse outline.** For each paragraph, write its role in a few words and its first eight words. Mark a paragraph that has two roles, or none that you can name.
2. **Find the yardstick.** The metric, the baseline or the requirement has to be defined before the first result value, and the baseline has to keep one name.
3. **Check the edges of each section.** The first sentence states the purpose, bridges from what is in hand, or names the object. The last sentence is a verdict, a number against its baseline or requirement, a caveat or a hand-off. Where a section stops on a setting or on a bare pointer, and it holds a verdict or a hand-off that can come last, move the setting inward; if it holds none, leave the order and ask.
4. **Order each method section**: purpose, the map of what follows, definitions, the procedure with its reasons, the check. Move every reason to the sentence of its choice and every definition before its first use, inside the subsection.
5. **Gather the settings** into one paragraph per set-up section, so that no setting stands between a claim and its evidence. A table for the settings is a proposal for the report.
6. **Walk the floats.** Each needs a sentence that introduces it and a sentence that reads it. Floats are cited in number order.
7. **Check the results passage** for its parts: reference point, headline, cause, harder cases, the failed case, checks, the limit. Move a reference point that comes after its headline; do not reorder a passage that already argues.
8. **Caveat ledger.** List each caveat and every place where it appears. Keep the full statement where it bites. The principal one may recur as a clause in the abstract and as one sentence in the conclusions.
9. **Echo check.** The abstract, the preview in the introduction, the results and the conclusions carry the same headline, the same word for the baseline and the same conditions. A headline rounded the same way at both ends, with the full value in the results, is one form (judgement). The conclusions hold no result number that the body lacks.
10. **Map check.** The roadmap, the headings and the plan sentences agree with one another.

*Stop rule.* Add no recap, no moral and no roadmap. Add a plan sentence only to a section with three or more parts, and a locator only where a reader would otherwise search. A move across subsections, a new heading, a merged section and a deleted passage are proposals. Do not move any count toward a corpus median. Note every move for the report.

### 4.2 The results pass

1. **List the values** of each results paragraph and mark where else each one stands: a table and its row or a caption, with the same digits and uncertainty; a figure that prints it; or nowhere.
2. **Fix the headline and what it is judged against.** Name the headline numbers. Check that each has its condition and the baseline or requirement it is judged against in the same sentence, and that its form is the same in the abstract, the results and the conclusions. If it is not, report it; do not choose between the forms.
3. **Give each float one reading.** After the pointer: what to look at, the sign or trend against the named baseline in words, its cause, and a value only where the reading is a size. Use only what the draft states. From a table you may state the sign or the rank that its cells show, marked in the report as a reading to check; from a plot use only what the text or the caption says. A value or a cause that the draft lacks is a question for the authors; do not read a value off a plot yourself.
4. **Read each table as a whole** in one sentence: the sign of every comparison and the largest gap, the dominant row, one rounded value per regime, or the row that is the result.
5. **Recompute what the prose derives.** Every difference, ratio, fraction in words ("one third") and multiple of an uncertainty ("four times its uncertainty") is checked against the values in the floats. Report one that does not follow, and report one value that stands for two different quantities (the same numeral given for two leads over two baselines).
6. **Leave the uncertainties in the floats** and put the verdict in the prose, in a full polish and under case 1 of "What never changes"; in a light edit propose it. Where the draft's verdict is missing ("consistent with zero", "within the statistical uncertainty"), ask; a verdict is a claim. A paired difference whose verdict the printed values cannot rebuild keeps its own uncertainty (section 3, fault 1). When the uncertainties contradict the wording of a claim (two values said to differ whose uncertainties overlap), leave both values with their uncertainties in the sentence and ask.
7. **Check each comparison.** It names its baseline and its direction, and it is given as two values side by side, as a factor, as a relative change with both end points, or, when paired, as a difference with its own uncertainty. One ratio is never given both as a factor and as a percentage, and a percentage is not called a factor.
8. **Repair number lists** by section 5 in a full polish, and propose the repair in a light edit. Repair the opposite fault, a claim that cannot be checked, by adding the value that the draft or its table already holds.
9. **Captions.** Open each figure, the rendered PDF or image where you have it, before you edit its caption or its pointer: a caption has to match the figure in panels, colours and labels. Keep in the caption the limit of what is drawn, the definition of a plotted element and how a point was obtained, and add no result to it. A result, or a sentence that explains or argues, that the draft's caption states stays there, with the move into the text proposed in the report; when the user asks for captions without results, the sentence moves into the text after the pointer with the same statement and digits, and the move is reported. In the F-own profile it stays. A statement made in both the text and a caption keeps both copies unless the authors agree to drop one.
10. **Apply the test** to every result that a passage claims: without the float, can a reader say how large it is and against what?

*Stop rule.* No value that stands nowhere else leaves the text, except under exception 2(b) of "What never changes". No value, verdict or mechanism is added that the material lacks. A paragraph is not thinned because its count of values is high: a selection paragraph may rightly hold fourteen or sixteen cut values (W_MONOW, line 282; A_IDM, line 118). The count only says which paragraphs to read again.

### 4.3 The voice pass

Work paragraph by paragraph.

1. **Say in one line what the paragraph is for.** If you cannot, the trouble is architecture, and you go back to 4.1.
2. **Restate it.** Restate the content for yourself in two or three plain sentences, as you would explain it to a colleague. A phrase of the draft with no counterpart in that restatement is a candidate to cut. A reason, estimate or admission that the restatement needed and the draft lacks is a question for the authors, not an addition.
3. **Ask of each sentence whether it adds a fact or a reason.** A sentence that only announces what the next one says, restates what was already said, or evaluates without adding a comparison, a number or a cause, is merged into its neighbour, or in a full polish cut, and listed in the report with the reason. A hand-off at the end of a section, a plan sentence at the head of a section with three or more parts, a verdict, and a sentence that says what a result implies for the experiment or the next step are not such sentences: they stay. A closing moral that adds no comparison, number or cause is such a sentence.
4. **Attach reasons.** Each choice has its reason in the same or the next sentence, and each surprising number has its mechanism, when the draft gives one.
5. **Let length follow load.** A verdict, a hinge or a bare fact may be short. A claim with its reason is one sentence. Do not split a reason from its claim, and do not vary lengths for their own sake. Then look at the lengths in section C of the checker: three or more sentences of 14 words or fewer in a row outside an inventory (flagged in E(b)), or a sentence of 45 words or more that is neither a list nor a definition (E(f)), deserves a second look. A causal word that joins two sentences asserts a link; add one only where the draft states the link, and list it for the authors.
6. **Run the pattern audit** of principle 7 in `SKILL.md`. Recast what the corpus does not use; for the patterns that are rare or uncertified, take the action that principle gives; for what the corpus uses with content, apply the content test.
7. **Check the register.** Shorten a qualifier at its second use, state a caveat once, and turn a rule into the step and its reason where the draft gives the reason. A statement about how the analysis was governed that bears on the validity of a result stays once, where it applies, in the past tense, with its outcome; its repetitions and the register of a log around it go (section 2).
8. **Calibrate.** One hedge per uncertain statement, both exactly as the draft has them; a modal on a measured value is a question for the authors and stays. Keep a judgement word that has its ground beside it.
9. **Reread the paragraph as a whole.** Where a sentence makes you go back to its start, its verb is late or it has two jobs.

*Stop rule.* Leave alone a sentence that is clear. Never cut or join sentences to move a statistic, and never choose between two wordings by a count. The following are not voice and are never added: a casual register, contractions, direct address, exclamation marks (none in about 105,000 words of the corpus); a joke; invented doubt; a question, an "Of course" or an aside that answers no real objection; a planted error or a drifting term. The slips in the corpus are evidence that its texts were not smoothed. They are not models.

## 5. When a value may leave a sentence

A value that exists in no table and no figure has its only home in the sentence; deleting it deletes a result. A value that a float also holds can leave the prose and free the sentence to say what it means. "What never changes" in `SKILL.md` separates the two cases; this is the procedure for a full polish.

1. List every value of the paragraph and mark where else it stands: a table and its row or a caption, with the same digits and uncertainty; a figure that prints it; or nowhere. Look at the cell itself: the same numeral with another uncertainty, or in another row, is not the same value. A point drawn on a plot is not a printed value.
2. Case 1, values that a float also holds. Keep in the sentences the headline (in its exact form), the baseline or requirement it is judged against, and the values a reader needs for the size of the result. The others may leave the sentence, or be said in words at a coarser precision, when the sentence does not need their digits; the uncertainty of a kept value may be left to the float that gives it. For each value taken out, keep its claim in words at the same strength. A clear effect keeps the plain indicative ("at every level", "more than doubles"). A marginal one keeps its hedge, in words the corpus uses: "consistent with zero", "within statistical uncertainties", "no clear further gain". A rounding that would change a verdict is not allowed.
3. Case 2, values that stand nowhere else. Leave them in the text in their exact form and propose in the report the table row or column that would hold them. When the authors agree, add the row and then treat the values as in step 2. When the user has asked for fewer exact numbers and the digits carry nothing for the claim, a value may be said in words; the report marks it "no longer printed exactly anywhere".
4. State the shared condition once, at the head of the paragraph. Keep each caveat once, beside the claim it limits. Close on the mechanism, if the draft gives one.
5. Report under "Moved and removed" every value that left the prose or was said in words, with the place where the exact value stands; list each word of size that you worked out ("more than doubles") with its arithmetic.

The corpus shows both ends. A table of 32 distances is read in one sentence: "SAVAE performs better (a lower W-distance) for all training and interpolated geometries evaluated compared to GAAM, in some cases by two orders of magnitude." [W_CALOSIM:390] A list with no table behind it stays a list: "are 618906, 719349 and 818201 respectively." [W_UNCERT:336]

## 6. Polishing a part of a paper

Before you edit one section, read the abstract, the conclusions and every table and caption that the section cites, so that you know the yardstick, the name of the baseline, the headline and where each value also stands. If they are not available, ask for them; until then treat every value as standing only in the text, and let none leave a sentence.

Do not change in that section a form that the rest of the paper also uses: a term that the draft defines, a naming formula, an abbreviation, a spelling, the form of the references to floats. A form changed in one passage only makes the paper inconsistent. If such a form ought to change, propose the change for the whole paper in the report. A pointer or a sentence just outside the lines you were given that has the same fault goes into the report, not into the edit.

## 7. Restructuring

Restructure when the user asks for it, or propose it when the architecture pass keeps failing for reasons that no move inside a subsection can cure. The commonest cause is lab-notebook order: first we tried X, then Y. A paper is ordered by dependence and by the question it answers.

1. Write down five things and show them to the user: the claim and its yardstick in one sentence; the gap and why it can be closed now; the ladder of cases, from the reference point to the hardest case; the float that carries each claim; the headline with its condition. If one is missing from the material, ask.
2. Propose the outline: the sections in order, one line on what each is for, and for each float its job. Mark the floats that exist and those that would need new work. Wait for agreement.
3. Carry it out in this order. Compare the abstract, the purpose sentence and the conclusions, which must make the same claim with the same numbers. Order the sections by dependence. Give each measured quantity or each case its results passage, ending on a verdict. Move each choice next to its reason and each caveat to the place where the assumption is made.
4. Give the leftovers their place. A dead end becomes one sentence with its reason ("Several architectures were explored without success." [W_CALOSIM:233], followed by one sentence per option), or goes. A side study becomes a robustness check whose verdict stands in the main text. A null or closure test becomes validation, placed before the main result. A variation goes to an appendix that the main text cites with its verdict.
5. Run the three passes on the restructured text, then the inventory. Nothing may have dropped out on the way: compare the list of statements as well as the list of numbers.

## 8. Drafting from notes

1. **Collect.** The purpose in one sentence. The yardstick: the requirement as a number, or the baseline and how it was run. The headline numbers with their conditions and their uncertainties. The list of floats and what each is meant to show. The choices with their reasons, what was tried and dropped, what failed and why, and the limits of the result. The journal, the co-authors and the profile.
2. **Ask or mark.** Where an item is missing, ask for it or leave a named placeholder such as [requirement?] or [uncertainty on the efficiency?]. Never drop a claim because it lacks a number: keep it and mark the gap. Give each placeholder its own name, and never one letter for two quantities.
3. **Decide the tables first.** Values that are compared across cases go into a table, which you draft or describe; the paragraph then reads it. Otherwise the reason "it stands in no float" decides nothing, because you decide the floats.
4. **Outline** the sections by dependence and the results by the parts of principle 4 of `SKILL.md`; fix the float list in the order of the argument.
5. **Draft** the abstract and the introduction from the orders of jobs in `SKILL.md`, then each section (its opener, the map, the procedure with its reasons, the results with their causes), then the captions, then the conclusions with the headline of the abstract. For a single section, steps 1 to 3 and 7 still apply.
6. **Define** standard variables and tools at first use even when the notes do not, by their standard definition, and ask the authors to check each one.
7. **Check against the notes.** Every number, unit and hedge of the draft is in the notes, and every number of the notes is in the text, in a float, or listed in the report as left out. Then run the three passes and the checker.

**Verdicts.** A verdict that follows by arithmetic from two numbers of the notes (a value against a requirement or a baseline that the notes state) is written, and the report lists it for confirmation with the arithmetic (invented: "1.3 ns against the required 1.5 ns: meets"). A verdict that needs a judgement (agreement within uncertainties, a significance, "better") is asked, not written. When the notes give no mechanism for a result, leave a placeholder in the text and offer your best candidate in the report, marked as a suggestion to confirm. In paper text, leave [ref] where a claim needs a citation. In the report you may name a standard reference that you are sure of (authors, year, title), marked "please verify"; never guess an arXiv number or a BibTeX key.

**Output.** Text drafted from notes is returned as LaTeX unless the user names another format. Placeholders stay in English in the text and are explained in the user's language in the report.

**Notes in Chinese.** The paper text is English; the explanations, the report and the questions are in Chinese. The points below are judgement: the corpus holds no translated text.

- Write each English sentence from the content, in the patterns of this skill. A sentence-by-sentence translation carries over the order of the notes, in which the background and the reason often come first and the claim last, and their chains of comma-joined clauses. In the paper the claim comes early with its one reason attached.
- Keep every symbol, number and unit as given. Convert number words with care (万 is 10^4, 亿 is 10^8) and state each conversion in the report.
- Keep each statement at the certainty of the notes. 约, 大约, 左右 and 上下 become "about"; 可能 becomes "may" or "could"; 基本一致 does not become "in excellent agreement".
- Multiples and changes are traps. 加大一倍 is "doubled", and 慢了一倍 is "twice as long", not "half as fast". 提高了 X is "by X", and 提高到 X is "to X". A percentage change of a percentage (效率提高了 5%) can mean five points or five per cent of the value: ask which.
- Bounds and directions are traps. Ask whether 以上 and 以下 include the bound. 好于 said of a resolution or an uncertainty means smaller, so "好于 50 ps" is "below 50 ps".
- Ask when a term has more than one English rendering that a physicist would tell apart: 精度 (precision, accuracy or resolution), 误差 (error or uncertainty), 效率 against 接受度 (efficiency or acceptance). 显著 claims a statistical test when it becomes "significantly": ask whether one was made, or give the two numbers.
- Do not carry over the stock openers of translated prose ("With the development of ...", "In recent years", "plays an important role in"). The introduction opens on the physics.

## 9. Feedback on a draft or a figure

Feedback is a diagnosis. Check in the order of the passes, because a structural fault makes the sentence-level points beneath it moot, and report by importance, the largest point first.

- Give three to six points. For each, name the passage (section and first words, or the line), what the reader loses, and the repair. Invented example of a point: "The method section justifies the cut two paragraphs after using it; move the reason into the sentence of the cut." That is feedback; "The flow could be improved" is not. A list of thirty small points hides the three that would change the paper.
- A departure from a habit of the corpus is not a fault by itself. Name it only when you can say what the reader loses; a venue may expect a "Related work" section, and a sound introduction may open its contribution with "We propose".
- Say what works and should not be touched in a later revision.
- Rewrite a passage only when asked, or offer one rewritten paragraph as an illustration and mark it as such.
- End with the questions a referee would ask (section 11).
- For a figure, check the design and the caption against `results-and-figures.md`, and name concrete repairs: which panel lacks a unit, which two colours encode the same thing, where a ratio panel or a break-even line would make the claim visible. A polish cannot redraw a figure; a missing key or unit is a note for the authors.

The report headings of section 10 are for edited text; feedback does not print "Inventory: identical".

## 10. What to report back

Return what the user asked for, in the order and format they asked for. By default return the text first, in the format of the input (LaTeX stays LaTeX; text drafted from notes is LaTeX), ready to paste. Then the report, in the user's language, in words the user already knows; do not use this skill's labels ("yardstick", "case 1", "ladder") without saying what they mean. The lists under "Moved and removed" and "Inventory" are complete, in compact form, because the authors check the edit against them; "Changes" and "Questions" are short, because the text is the deliverable.

The fixed format has six headings. Leave out a heading that has nothing under it, except Inventory.

1. **Changes.** The main ones, three to six lines of one sentence each. Say which depth the edit had.
2. **Moved and removed.** Every sentence, value or caveat that changed place, with origin and destination. Every sentence that was merged or cut, quoted, with the reason. Every value that left a sentence or was said in words, with the place where the exact value stands (table and row, caption, figure) or "no longer printed exactly anywhere". Every causal word that you added between two sentences.
3. **Inventory.** "Identical" (numbers, units, uncertainties, citations, labels, equations, hedges), or each difference with its reason.
4. **Questions for the authors.** A choice without a reason; a number without a condition, a baseline or an uncertainty; a requirement whose outcome the text never states; a caveat without what still holds; an unclear "This"; numbers or statements that disagree; each verdict, reading of a table or word of size that you worked out, with the arithmetic; placeholders left in the text. Then at most three or four of the questions a referee would ask, the most important first.
5. **Proposed, not done.** Restructuring across subsections; a table row for values that stand only in the text; a number list left for a full polish; praise words to remove; changes of form for the whole paper; passages that the checker lists and that were left as they are, with the reason.
6. **Conventions.** Each point where the journal or the collaboration decided against the profile, and which form was used. For a paper to an APS journal whose claims or explanations you drafted or revised, remind the authors that the journal asks them to declare substantive use of AI (`journal-style-aps.md`, on end matter).

An invented report, for a made-up full polish of a section on a muon-chamber alignment:

> **Changes.** A full polish of Sec. 4. The section now opens on its purpose. The reason for the 5 mm cut stands in the sentence of the cut. The paragraph on Fig. 4 reads the figure: the trend, one value, and the cause that its caption gives.
> **Moved and removed.** The reason for the 5 mm cut: from the end of the section into the sentence of the cut. Six of the eight residual widths: out of the prose; all are in Table 2, rows 1 to 8. Cut: "As described above, the alignment uses cosmic-ray tracks." (it repeated the first sentence of the section).
> **Inventory.** Identical, apart from the six widths listed above.
> **Questions.** Is the 30 μm requirement per chamber or per layer? The abstract says 28 μm and Section 5 says 29 μm. A referee would ask whether the alignment sample overlaps with the sample used for the resolution.
> **Proposed, not done.** A row in Table 2 for the two widths at 40 °C, which stand only in the text. Moving the sentence on thermal expansion from the caption of Fig. 4 into the text. "Excellent" before "agreement" in line 212.
> **Conventions.** "Figure" at the start of a sentence and "Fig." inside it, by the APS rule.

## 11. Questions a referee would ask

Style is half of the work; the other half is what a referee will ask first. Raise these as questions in the report. Do not answer them in the paper text by invention. When a quick estimate settles one (a velocity, a scaling with luminosity), do it and give the result in the report.

- **The comparison.** Was the baseline run on the same sample, with the same selection and the same effort in tuning, so that only the new ingredient differs? When a gain combines several new ingredients, how much comes from each?
- **The size of a difference.** Is a difference between two methods larger than the spread between random seeds, or than the statistical uncertainty of the test sample? When both methods ran on the same events, is the uncertainty of the difference itself given? The corpus gives little guidance here: most of it is projections and toy studies, its two measurements quote an uncertainty for the result and for nothing else, and none of its papers prints a paired difference (judgement).
- **Definitions.** What is the denominator of an efficiency? To which selection does a quoted number refer? What is the reference point of a time or a distance?
- **The yardstick.** Is the metric the one the physics needs, and is the idealized bound really unreachable?
- **Validation.** Does the method recover a known answer? Is the test sample independent of the training sample, and was anything chosen on the data that the result also uses?
- **The limit.** Where does the method stop working, and does the paper say so? Does the headline depend on a principal assumption, and does the abstract carry it as a condition?
- **Realism.** Which of the results holds only in the simulated or idealized setting?

## 12. The checker in these procedures

Run `python3 -I -B scripts/paper_check.py main.tex` before a polish of more than about a page and again after it, and run it with `--diff` for the inventory. The path is relative to this skill's folder; the checker reads LaTeX only, so save pasted text as a `.tex` file in a scratch directory first, and write the edited version beside the authors' file rather than over it. `scripts/README.md` gives the options and the counting rules.

- Use the list of passages (section E of the report) as the place to start reading: E(a) lists the paragraphs that the number-list test selects, E(b) the runs of short sentences, E(c) and E(d) repeated frames and repeated long sequences, E(g) sentences in the register of a log. A flag asks for a second look; the corpus itself would draw some.
- Read the summary beside the corpus ranges as a description. A draft inside every range can still hold a number list, a buried headline or a paragraph of morals, and a draft outside a range can be sound: the corpus runs from 7 to 31 quoted values per 1,000 words, and both ends are good papers. The line on the monotony index after 300 shuffles is the one test of rhythm that the checker makes (`SKILL.md`, principle 5).
- On fewer than about a hundred sentences the rates mean little. In A_SAC the median of 44 consecutive sentences runs from 18 to 23.5 words (count by the earlier skill).
- Never report a statistic as a result of the polish. Report what changed for the reader.
