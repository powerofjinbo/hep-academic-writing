# Results and figures: telling results as a story

Read this file when you write or repair a results passage, a figure or table reference, a caption, a comparison, a statement of uncertainty or an equation, and whenever a paragraph reads as a list of numbers that the figures and tables already show. It holds how many values the seventeen papers put in running text, which values earn a place there, how a figure and a table are narrated, how comparisons and uncertainties are worded, how headline numbers and captions are treated, the rules of figure design, the equation in its sentence, the number list with its repair, the opposite failure, and the results pass.

**Evidence.** Seventeen papers: twelve of the Whiteson group (W) and five documents led by Frankenthal (F; A_IDM, A_ETA and A_SCOUT passed CMS editing). *Early* papers are from before 2023 (A_SAC, A_PROC, W_UNCERT, W_TRIBOSON) and cannot have had help from a language model; the *letters* are A_IDM and A_ETA (2023); *late* papers are W_TRACK, W_HNL, W_NONHELICAL (2025), W_TIME and W_CHARM (2026). A "value" is a quoted value as `scripts/paper_check.py` counts it in section B: a numeral with a unit, a percent, a decimal or an uncertainty; integers from 0 to 12 without a unit are left out. Section types were assigned per paragraph by hand. What each float gives the prose, and the kind of each value, are hand counts made while reading the papers for this skill ("by reading": sixteen in full, A_SCOUT in part); a passage said to have been judged a weakness was judged so on that reading. Quotes are verbatim LaTeX in double quotation marks, cited [TAG:line] (source files in `corpus-and-measurements.md`); "[...]" marks a cut. Every range describes practice. None is a target, and no value is removed or added to move a density. What may happen to a value when a text is edited is stated once, in `SKILL.md`, "What never changes"; this file refers to it and does not repeat it.

## 1. How many values stand in the running text

Values per 1,000 words by section type, as median (range) over papers (tool; the rates by section type are rounded once, from the counts); the last column gives the share of results paragraphs with 0 / 1 to 2 / 3 to 5 / 6 or more values, pooled. `corpus-and-measurements.md` has the table per paper.

| | Main text | Abstract | Introduction | Method | Results | Conclusions | Results paragraphs, % (n) |
|---|---|---|---|---|---|---|---|
| W (12) | 16.9 (7.3 to 23.6) | 6 (0 to 44) | 2 (0 to 18) | 22 (7 to 38) | 25 (7 to 45) | 4 (0 to 40) | 40 / 27 / 17 / 15 (121) |
| F (5) | 22.2 (17.5 to 31.1) | 18 (0 to 57) | 10 (0 to 16) | 26 (17 to 34) | 22 (4 to 39) | 21 (5 to 35) | 34 / 22 / 29 / 15 (118) |
| early (4) | 16.7 (12.1 to 27.5) | 27 (0 to 57) | 6 (0 to 14) | 21 (7 to 34) | 14 (4 to 34) | 10 (2 to 29) | 42 / 29 / 16 / 13 (31) |
| late (5) | 15.8 (7.3 to 23.6) | 4 (0 to 39) | 2 (0 to 18) | 24 (9 to 27) | 22 (9 to 35) | 3 (0 to 27) | 45 / 26 / 20 / 9 (66) |

1. **Numbers do not pile up in the results.** Method text is as dense as results text in both groups; in A_SAC the set-up sections are two to three times as dense as the results. Most quoted values are settings, thresholds and conditions: 36 of 50 in W_TOP, 55 of 78 in A_IDM, 40 of 78 in A_ETA (by reading).
2. **Own result numbers are few.** Where they were counted, a whole paper states 1 to 10 in prose: A_PROC 1, W_NONHELICAL 3, W_UNCERT 3, W_CALOSIM 3, W_TOP 4, A_SAC 4 headline values, W_MONOW 5, A_ETA 5, W_TIME 9, W_TRACK 9, A_IDM 10. W_TRIBOSON has 43, because its limit plots have no table. The count follows from how many results a paper has and whether it has tables; it is not a budget.
3. **About six results paragraphs in ten carry at most two values** (148 of 239; 68% in W, 56% in F). The two letters are the exception (no results paragraph without a number; four of seven with six or more), in paragraphs of six to eight sentences.
4. **No shift with date.** Main-text density has a median of 16.7 before 2023 and 15.8 in 2025 and 2026.

W_TRACK (7.3 per 1,000 words) and A_ETA (31.1) are both sound, and a draft inside the range can still hold a number list (section 10). Tool and hand count disagree strongly for the results of W_CALOSIM and W_UNCERT, where the tool takes geometry labels for values or misses symbolic conditions, so read a density as an order of magnitude.

*What changed from the two earlier skills.* Both pushed numbers into the prose (one flagged every results claim without a number; the other said to read a number off every figure), and neither set an upper side. The seventeen papers show few result numbers in prose and many in floats.

## 2. Which numbers earn a place in the prose

A value enters a sentence when one of five things holds. Otherwise it stays in the float, and the sentence gives its sign, rank or trend in words.

1. **The reader needs it to repeat or judge a step,** and it comes with its reason: "To satisfy typical trigger requirements~\cite{ATL-DAQ-PUB-2019-001}, the photon must exceed 145 GeV." [W_TOP:246]
2. **It is a headline, with condition and reference:** the efficiency of one benchmark is "somewhat less efficient than the much simpler task of background-free tracking, which scores 91.5\%." [W_QUIRK:330]
3. **It gives the size of what a figure shows,** where the reading is a size (an end point, a plateau, a range, a ratio): "At low masses, coupling values are probed down to $\approx 0.6$, while at higher masses, the limits are expected to be marginally weaker." [W_MONOW:383]
4. **It is itself the argument,** such as the price of a cut: "while retaining approximately 70\% of the signal yield" [A_IDM:95].
5. **It exists in no float:** "generation takes 140.5 ms/shower for GAAM, compared to 0.568 ms/shower for SAVAE, as a result of the parallel nature of the self-attention architecture." [W_CALOSIM:394]

What stays out: table cells, values per bin or mass point, yields, efficiency curves, fit parameters, the breakdown of an uncertainty. Of the 23 tables followed one by one, 16 give no cell to the prose (among them 24 yields in W_TOP, 60 budget entries in W_CHARM, 28 limits in W_TRIBOSON). Five give one to three rounded summaries or the chosen setting, one gives its signal-region row (A_IDM), and one is recited: W_MUONISO, 12 of 14 values, which was judged the paper's weakness on reading.

Reason 5 binds an editor. What may happen to a value that stands only in the running text is set out in `SKILL.md`, "What never changes".

## 3. Narrating a figure

**Numbers per float** (a hand tally of 142 floats, good to about ±5). 96 give the prose no number, 31 give one or two, 15 give three or more. In W the split is 72 / 15 / 11 of 98; in F 24 / 16 / 4 of 44, and in A_SAC alone 6 / 9 / 0 of 15. W tells most figures in words; A_SAC reads one or two numbers off most. Nobody reads off more than about four, except W_TRIBOSON.

**Two ways in.** Either form serves if the reading follows.

| | Form | Where |
|---|---|---|
| Pointer first | A sentence whose subject is the float or the plotted quantity ("Figure N shows X", "X is shown in Fig. N"), then one to four reading sentences | F throughout, and most W papers. No F document has a "see Fig. N" outside parentheses. |
| Claim first | The claim, then the pointer after a semicolon ("...; see Fig. N") | W_CHARM (10 of 13 pointers), W_TRIBOSON, and at times three other W papers |

"\cref{fig:peak_linearity} shows the collected charge as a function of deposited energy." [A_SAC:383] is the first form; "Our limits agree with the published results to within 10\%, despite our simplified treatment of systematic uncertainties; see Fig.~\ref{fig:limit_val}." [W_CHARM:342] is the second. Default for a paper by a few authors: pointer first, because the reader learns what the picture is before being told what to conclude; keep a claim-first pointer that a draft has when the reading stands beside it. The pointer stands where the float is first needed, floats are cited in number order, and the pointer and the caption use one name for the plotted quantity.

**The reading sentences.** A figure seldom gets all of these, and their order varies.

- *What to look at:* "The distributions of $d_0,\phi_0, 1/p_{\textrm{T}}$ appear bimodal, indicating alternative minima." [W_TRACK:355]
- *The trend in words* (list below).
- *A value, where the reading is a size:* at most one or two from a float, and often none, with its condition; the sentence before or after holds the baseline: "Projections for 3000 fb$^{-1}$ take the limit up to 37 TeV." [W_TRIBOSON:832]
- *The mechanism,* in the same sentence or the next: "reported efficiency drops by a factor of $\approx2$; this is due to the two quirk tracks overlapping nearly exactly" [W_QUIRK:351]
- *What the figure decides:* often a verdict clause, as in "which comfortably meets the \SI{200}{\ps} timing requirement" [A_SAC:421].

What every results float needs in the prose is its sign or trend against the named baseline and its cause; the headline needs its size. When a main-result figure has regimes or panels, read it regime by regime in panel order: "For the $Z'$, the $\epsilon_c=0.6$ working point has a gain greater than 1 across the full mass range; for the $T$, there is gain for lower masses." [W_CHARM:238]. A layout, a photograph or a schematic needs only its pointer.

**Do not copy the bare pointer.** A float announced and never read was judged a weakness on reading in ten papers, among them five of seven figures in A_PROC and the headline figure of W_TOP: "Limits as a function of the $T$ mass are shown in Figure~\ref{fig:xs_limit_summary}." [W_TOP:281] is all its text says.

**End on the mechanism or the number, when the draft gives one.** A closing moral such as "This highlights the importance of constraining the background model uncertainty in the signal region." [W_TIME:455] occurs three to five times per paper in the five late papers, W_MUONISO and W_QUIRK, and about fourteen times in A_SCOUT, against none to two in each early paper and each letter (by reading). Write none. The mechanism that closes a paragraph is the authors', at the strength they gave it.

**Trend sentences, by what they describe.**

- Rise and fall, with the cause attached: "The efficiency falls as the number of hits increases, reflecting the challenge of reconstructing tracks with complex in-and-out trajectories." [W_QUIRK:302]; "As expected, the limits on effective cut-offs weaken as we go up in effective operator dimension, as the scalar production cross-section becomes suppressed by multiple powers of the effective cut-off." [W_TRIBOSON:830]
- Plateau, saturation, no dependence: "Adding cones tends to increase performance up until nine cones are used, after which there is no clear further gain in AUC." [W_MUONISO:154]
- Where an advantage begins and ends: the W_CHARM sentence above.
- Ordering of curves or methods: "As expected, the bound is not quite as strong as in the known-oscillation case, but remains stronger than the time-independent bound." [W_TIME:409]; "The adversarial and data-augmentation approaches are somewhat weaker due to the inherent compromises of their methods." [W_UNCERT:294]
- Agreement: "The shapes of all observables used in the $ABCD$ procedure were found to agree within uncertainties between the VR and the SR, and between data and MC simulation." [A_IDM:134]
- A regime where the method fails, said flatly: "CATHODE struggles for rapid oscillations (small $T_{\rm Period}$), due to the difficulty for neural networks to learn high-frequency patterns" [W_TIME:409]

A trend sentence in the corpus names the regime, uses a plain verb of motion or rank (falls, merges, remains, struggles) and gives the cause (as, due to, reflecting), the same in 2021 and in 2026. These are its parts, in no fixed order and not all in every sentence. A word of size (somewhat, not quite, no clear) is the authors' judgement: keep theirs and add none.

## 4. Reading a table

One pointer sentence, then one sentence that reads the table as a whole. Four readings occur:

- the sign of every comparison and the largest gap, for 32 distances: "SAVAE performs better (a lower W-distance) for all training and interpolated geometries evaluated compared to GAAM, in some cases by two orders of magnitude." [W_CALOSIM:390]
- the dominant row, for 60 entries: "The dominant effect is uncertainty in the charm-tagging efficiency." [W_CHARM:240]
- one rounded value per regime, for 26 points: "and efficiencies are very high, $\approx90$\%." [W_QUIRK:350]
- the one row that is the result, each observed yield with its prediction in parentheses (A_IDM line 183).

The caption says how to read a cell: "The lowest value for each distribution comparison is bolded." [W_CALOSIM:346]. The table is what frees the prose. Without one the text turns into a list: one paragraph of W_TRIBOSON holds 15 values. The opposite weakness is a pointer with no reading, for 30 cells: "Means and variances are presented in Tab.~\ref{tab:helical_parameters}." [W_TRACK:287]

## 5. Comparisons and uncertainties

**The reference.** A result is judged against a requirement where the work has one, and otherwise against a baseline. A_SAC states its requirements as numbers before any result and closes its results against them. The W papers build the baseline with their own machinery and switch off only the new ingredient, so that shared biases cancel: "Limits from the untagged and tagged spectra are computed with the identical machinery" [W_CHARM:107]. Some add a bound that shows the room left, and say why it is out of reach: "gives an upper bound on what might be achieved through extremely effective optimization" [W_TRACK:255]. The realistic number comes first and the limiting case second, with its condition: "In the limiting case of a completely unconstrained background, we find that this improvement factor is $\approx$ 7." [W_TIME:486]. All seventeen name the baseline and the direction of every comparison. A gain is stated with its cost where it has one ("Even coupling two of them provides only 11\% of geometric acceptance, while doubling the cost." [A_SAC:211]), and the weaker option is given the case in which it would win. Never invent a requirement; if a draft has no reference for a result, ask the authors. A requirement whose outcome the draft never states is a question for the authors too. When a requirement is relative (A must fall less than B) and the draft does not state the outcome for B, the result cannot open the sentence: state the requirement first and then the outcome that the draft gives, and write no outcome that the authors did not state.

**Forms of comparison.**

- A factor, with direction and baseline: "the hadronic mode is nearly 10 times as sensitive as the leptonic mode" [W_TOP:302]. "Factor of" occurs 28 times in the seventeen sources.
- Two absolute values side by side, the baseline second: "$56.3\%$ as compared to 10.2\% for the tracker trained on SM tracks" [W_QUIRK:300].
- Both values, then the factor worked out for the reader: two speeds, then "a relative factor of over 1,000" [W_TRACK:289].
- A relative change with both end points: "there is a drop of about 14\% in collected light between lengths of \SI{18}{\cm} and \SI{14}{\cm}" [A_SAC:284].
- A gap before and after: "almost fully closing the gap in AUC to the PFN from 0.026 to 0.003" [W_MUONISO:156].

Use a factor or a percentage for one number, never both, because the reader cannot tell which is meant (judgement). The corpus slips here twice, calling a percentage a factor: "by a factor of 10\%" [W_HNL:277] and "by a factor of roughly 30\%" [A_SAC:215]. Words of identity ("unchanged", "the same", "identical") say that two values are equal: use them only where the printed values are identical, and otherwise write "nearly unchanged" or give both values.

**Differences.** The default is the corpus practice: two values side by side, or a factor, with the uncertainties in the floats and the verdict in the sentence. "Percentage points" occurs in none of the seventeen papers; a draft that defines "points" keeps them. The exception is a paired difference: two methods run on the same events, samples resampled together, or trainings with correlated seeds. Its uncertainty cannot be derived from the two values, because their uncertainties are correlated, and a reader who combines the two quoted uncertainties in quadrature can reach the opposite verdict. Such a difference may be printed with its own uncertainty, once, with what that uncertainty decides in the same sentence (a form such as "a lead of X ± Y points, more than three times its uncertainty"). The corpus has no such case, so this rests on judgement and not on practice; how a method paper should word the spread over seeds or samples is not settled by the corpus either, and the nearest practice is the verdict form below, with the spread in a table. The same rule holds when values leave the prose: wherever the verdict on a difference cannot be rebuilt from the values printed beside it, the difference keeps its own uncertainty.

**The verb matches the evidence.** A projection is "expected" and takes "would" or "can"; a weak preference is "favored"; a decisive test "excludes" or "rejects". Use one verb per number in text, caption and abstract. The corpus shows the slip: a caption says "the Dirac hypothesis can be rejected at 69.2\% CL ($0.5\sigma$)" [W_HNL:381]. This paragraph is judgement taken from the earlier W skill, not a count.

**Uncertainties.** In running text a value with an uncertainty occurs 34 times in about 105,000 words. Eleven of the 17 papers have none (nine of W, A_PROC, A_SAC). The 34 are the headline measurement and its fit yields (A_ETA 9, A_SCOUT 4), observed against predicted (A_IDM 3), fitted inputs (W_CHARM 3, W_TIME 2, W_MUONISO 1) and the twelve table values that W_MUONISO recites. Captions hold three in all. Of 1,033 paragraphs, eight hold two or more such values. The uncertainties are in the floats: the W_NONHELICAL source has 52 "±", all in tables, and W_TRACK 50. In their place the prose carries:

- an approximator on a rounded value ("about", "roughly", ≈);
- a verdict: "with performance consistent within statistical uncertainties" [W_QUIRK:374]; "The reconstruction efficiency is 99.9\% and the fake rate is consistent with zero." [W_NONHELICAL:266]
- a floor: "a statistical significance in excess of 5 standard deviations," [A_ETA:163]

When a value with its uncertainty does enter a sentence, the same sentence says what the uncertainty decides: "$+0.088 \pm 0.077$, is consistent with zero." [W_CHARM:391]. The verdict is the authors'. When you derive one from the numbers, as in drafting from notes, list it in the report with its arithmetic for the authors to confirm. A measurement quotes the uncertainty of its result, with each term labelled, and gives the budget one order for every source: where it comes from, what is varied, what is taken as the uncertainty, how the terms combine (A_ETA closes with "Overall, we estimate the total systematic uncertainty" [A_ETA:278]). The evidence is thin here: most of the corpus is projections, toy studies and detector tests, and the two measurements (A_ETA, A_IDM) quote uncertainties for the result and nothing else.

## 6. Headline numbers in abstract, body and conclusions

Three practices occur, and the third is a slip.

- **The same digits each time.** A_SAC (four results in abstract, body and conclusions), A_ETA (the branching fraction printed identically three times), W_HNL (99.8% CL on five lines), W_TIME (the factor of two, three times).
- **The headline in words at both ends, numbers in the body only.** W_MUONISO, W_UNCERT, W_NONHELICAL, W_QUIRK and A_SCOUT have abstracts without a single value; A_IDM puts its reach in words.
- **Forms that drift.** W_TRIBOSON: "up to 35 TeV", "$0.5-35$ TeV", "up to 37 TeV", "as far as 35 TeV". W_CALOSIM: "over 70\%", "two orders of magnitude", then nothing. W_TOP and W_MONOW: an abstract range that the body's own values fall outside. W_TRACK keeps its factor of 1,000 four times but drops "more than" once.

Five of the six W phenomenology abstracts state the headline in numbers; the six W method abstracts hold two values between them. Neither clean practice is late: the first includes A_SAC (2018), the second W_UNCERT (2021). For a draft, choose one of the first two. Only the headline numbers recur, with the same digits, rounding and condition; every other number appears once. A headline rounded the same way in the abstract, the introduction and the conclusions, with the full value in the results, is one consistent form and not a drift (judgement). In a polish no form of the headline changes (`SKILL.md`, "What never changes"), and a disagreement between the places is reported, not settled. A preview in the introduction carries the proviso of its result. Section F of `scripts/paper_check.py` lays the headline numbers of abstract, results and conclusions side by side, matching a value at the same or a finer rounding.

## 7. Captions

**What the seventeen papers do.** Captions with at least one quoted value: W median 44% (8 to 85), F median 45% (43 to 75); before 2023 a median of 44%, in 2025 and 2026 of 29% (tool). Nearly all these values are conditions: luminosity, confidence level, benchmark masses, working point, panel settings. Results in captions are systematic in two papers (by reading): W_HNL (12 of its 54 caption values are results) and A_SAC (5 of 20 captions give a result or verdict). There are single cases in W_MUONISO, A_IDM and A_SCOUT and none in the other twelve. The caption without results is the majority practice in both groups (10 of 12 in W) and at both ends of the date range. Length: the per-paper median runs from 15 to 75 words in W and from 24 to 70 in F (tool). Captions open on a noun phrase and almost never say "we": 64 of 67 captions in five W papers in an earlier count, and all 27 captions of A_SAC and A_PROC by reading (section H3 of the checker agrees).

**The jobs of a caption, in order.** Leave out what does not apply.

1. *What is plotted,* as a noun phrase: the quantity and its variable. "Schematic layout of the PADME experiment." [A_PROC:61] is a whole caption.
2. *The conditions* that set this plot apart (sample, benchmark, luminosity, working point), and the origin of the numbers, so that the caption stands alone.
3. *The key, right after each noun it decodes:* "CATHODE learned time score (solid blue) compared to the true temporal modulation (dashed orange)." [W_TIME:418]; "\pbfII{} (red and blue) and SF57 (green) transparency profiles, compared to the Cherenkov spectrum (black, not to scale)." [A_SAC:173]. A mapping used across many figures is stated once: "color denotes the flavor and line style the scenario. Open markers are the published anchor values." [W_CHARM:593]
4. *The panel map,* in reading order: "Left: Gaussian hit noise, right: skewed hit noise model." [W_TRACK:329]
5. *One sentence that helps to read the plot.* Three kinds are common and are not results: a reading rule ("Narrower curves indicate more precise measurements having accounted for systematic and statistical uncertainties." [W_UNCERT:316]; "A ratio greater than one indicates the tagged search is more powerful (smaller $\sigma$)" [W_CHARM:273]); a limit of what is drawn ("Uncertainties are statistical only." [A_ETA:172]; "The background is time-independent, wiggles are statistical." [W_TIME:363]); and the origin of a visible feature or how the points were obtained ("The light yield is estimated by convolving the energy distribution of arriving photons with the PMT's QE profile" [A_SAC:289]).

When you draft a caption from notes before the figure exists, name the curves by their label or line style rather than by colours that nobody has chosen yet, and leave no placeholder such as [color?]; one note to the authors about styling is enough (judgement, from the earlier W skill).

A caption that states a finding looks like this in the two papers that do it: "The distribution shifts to the right and broadens with increasing length." [A_SAC:278]; "The fit yields a resolution of roughly 10\% at 550 MeV, which meets PADME's requirements." [A_SAC:395].

**Default.** No result values in captions; conditions are welcome. The text must then carry the result, which W_TOP's does not for its headline figure. Add no finding to a caption. A finding that a draft's caption already has stays where it is and is listed in the report as a proposal; when the user has asked for captions without results, move it into the text after the pointer, with the same statement and digits, and list the move. In the F-own profile it stays. A sentence taken out of a caption is never dropped, and a statement that the draft makes both in the text and in a caption keeps both copies unless the authors agree to drop one. *What changed:* one earlier skill said that the caption of a main-result figure carries the headline number, on the evidence of W_HNL; the other allowed a finding in up to two captions in five, on the evidence of A_SAC. Each generalised from its one caption-heavy paper.

## 8. Figure design

A polish cannot redraw a figure, so these rules serve planning and feedback; note a missing sketch, key, unit or reference line for the authors. Except for the first, they come from the earlier study of the rendered figures of five W papers and were not counted again on seventeen, so treat them as judgement with that support.

- **A picture of the idea first.** In 14 of 17 papers the first float is a diagram, a layout, a sketch or example trajectories of the object (counted on the sources; not W_CHARM, W_MUONISO, W_TRIBOSON), early A_SAC, A_PROC and W_UNCERT among them. Plan the figures as the storyline: the idea, the inputs, one worked distribution, the result against its reference, the plot that explains it, the checks.
- **The figure of merit as a ratio to the baseline, with a labelled line at 1,** and the baseline, the new method and any bound on the same axes. The answer then reads above or below one line, and the caption says which side is a gain.
- **One visual channel per factor** (colour for one, line style for another), with the mapping stated once.
- **Fixed colours.** Each method keeps its colour through the paper. Four of the five papers studied reuse a main colour for a new meaning, a slip that makes the reader decode each figure anew.
- **Paired panels change one condition** and share axes and scale; the changed condition is printed on the panel.
- **Draw the uncertainty that the conclusion depends on,** and say in the caption what the band contains.
- **Tables for numbers that readers will quote, figures for trends.** Axis labels use the words and symbols of the text.

## 9. Equations

An equation is part of a sentence and has four parts around it.

1. *What it computes, in words.* The mechanism comes before the symbols, and the lead-in names the quantity: "The figure of merit is $G$, the relative gain in limits on the product of the cross section and branching ratio" [W_CHARM:218]. In A_SAC the lead-in is a clause that ends in a colon: "The plot was fit to the empirical function:" [A_SAC:338].
2. *The display,* punctuated as part of the sentence, and numbered if later text uses it.
3. *The symbols,* in a "where" clause directly after it: "where $f(E)$ is the average fraction of energy deposited on the crystal." [A_SAC:344]
4. *What its values mean,* and which direction is better: "A value of $G>1$ indicates a gain" [W_CHARM:236].

The seventeen papers display 0 to 14 equations each (tool; median 6). In the earlier counts, "where" follows 14 of 34 displays in five W papers, and all four displays of A_SAC and the one of A_PROC follow a colon. A quantity that fits in a line is defined inline. In a polish an equation, a symbol and its definition are never changed.

## 10. The number list

**Recognise it.** A results paragraph walks through models, bins or channels and gives each its value, often with an uncertainty, in one repeated sentence frame, although a table holds the values or should. The corpus has a few. Its densest results paragraph is in W_QUIRK (line 360: 18 values in 137 words, four efficiencies and fourteen parameter labels). Three more were judged weak spots on reading: two paragraphs of W_TRIBOSON, one of W_MUONISO (three pairs of AUC and efficiency, each with its uncertainty), and a bare list of sample sizes: "are 618906, 719349 and 818201 respectively" [W_UNCERT:336]. A list can also be told in number words, as a run of criteria such as "twice", "half" and "three times its uncertainty"; no corpus paper has one, and the checker lists such paragraphs apart.

**When to look** (the 239 results paragraphs of the corpus):

| Per results paragraph | Median | 90th percentile | 95th percentile | Maximum |
|---|---|---|---|---|
| Quoted values | 2 | 7 | 8 | 18 |
| Values per 100 words (paragraphs of 40 words or more) | 1.6 | 5.3 | 7.1 | 13.1 |

A results paragraph with six or more values is in the top 15% (36 of 239). In most of those 36 the values are scan coordinates and conditions; about a dozen enumerate results case by case. Two values with an uncertainty in one paragraph is rarer still (8 of 1,033 paragraphs of any type). So reread a results paragraph that has six or more values, or more than five per 100 words, or two or more values with an uncertainty; section E(a) of the checker lists them, with a second list for paragraphs that hold three or more multiples or fractions in words. This selects a paragraph for reading. It is not a limit, and a selection paragraph may rightly hold fourteen or sixteen cut values (W_MONOW line 282, A_IDM line 118).

**Repair it.** What may leave a sentence, and on what condition, is set in `SKILL.md`, "What never changes"; the steps below apply it to a list.

1. List every value in the paragraph and mark where else it stands: a table or a caption with the same digits and uncertainty, a figure that prints it, or nowhere. The checker cannot see a value inside a figure.
2. Keep in the sentences what the paragraph needs: the headline in its exact form, the reference it is compared with, a value only where the reading is a size (one or two at most, often none), and every value that stands nowhere else unless that section lets it go.
3. Let the rest leave the sentences as that section allows. Where a value has no other home and may not leave, it stays, and the report proposes a table row or column for it.
4. For each value that leaves, keep its claim in words at the same strength: the sign ("at every level"), the rank, the size ("about half"). A clear effect keeps the plain indicative. A marginal one keeps its hedge, in the corpus's words: "consistent with zero", "within statistical uncertainties", "no clear further gain". A word of size that you compute from the values goes into the report with its arithmetic. Words of identity stand only for identical values, and a difference whose verdict the remaining values cannot rebuild keeps its own uncertainty (section 5).
5. State the shared condition once, at the head of the paragraph.
6. Keep each caveat once, in words, beside the claim it limits.
7. Close on the mechanism if the authors have given one, at the strength they gave it. Do not supply it.
8. List in the report each value that left a sentence or was said in words, with the place where its exact value stands, or with the words "no longer printed exactly anywhere".

**Two invented examples.** The studies are made up and no number in them is real. Each example says which case of `SKILL.md`, "What never changes", it shows, and each is an edit of a full polish; in a light edit the values stay and the repair is proposed in the report.

*A list whose values a table also holds* (a tau-identification network at four pileup levels). The draft's Table 3 prints, for both selections at each level, the efficiency with its uncertainty and the gain with its uncertainty.

- *Before (invented).* "Both selections are tuned to a misidentification rate of 1%. At a mean pileup of 20 the network reaches an efficiency of (81.2 ± 0.4)% against (74.9 ± 0.5)% for the cut-based selection, a gain of 6.3 ± 0.6 points. At 40 the values are (79.8 ± 0.4)% and (71.0 ± 0.5)%, a gain of 8.8 ± 0.6 points; at 60 they are (77.5 ± 0.5)% and (65.3 ± 0.6)%, a gain of 12.2 ± 0.8 points; and at 80 they are (74.1 ± 0.6)% and (58.2 ± 0.7)%, a gain of 15.9 ± 0.9 points. The cut-based selection loses efficiency as its isolation cone fills with pileup tracks, while the network sees the tracks one by one."
- *Repair A (invented), pointer first.* "Table 3 lists the efficiency of both selections at the four pileup levels, at the common misidentification rate of 1%. The network is the more efficient at every level, and its advantage more than doubles between the lowest and the highest pileup. At a mean pileup of 80 it keeps 74.1% of the tau leptons where the cut-based selection keeps 58.2%. The cut-based selection loses efficiency as its isolation cone fills with pileup tracks, while the network sees the tracks one by one."
- *Repair B (invented), claim first.* "At the common misidentification rate of 1%, the network is more efficient than the cut-based selection at all four pileup levels, and the gap widens with pileup; see Table 3. Between a mean pileup of 20 and 80 the cut-based selection falls from 74.9% to 58.2%, as its isolation cone fills with pileup tracks, while the network, which sees the tracks one by one, falls from 81.2% to 74.1%."

Both repairs show case 1, values that a table also holds. Every efficiency and every gain stands with its uncertainty in Table 3, so the uncertainties and the four gains may leave the sentences, and the report lists each of them with its place in the table. The values that stay keep the digits of the draft; the working point and the mechanism are the draft's. "The gap widens" is the sign that the four gains show; "more than doubles" is a size computed from two of them (15.9 against 6.3 points), so the report gives that arithmetic. Had Table 3 held only the efficiencies, the four gains would stand only in the text, and case 2 would apply to them. The two repairs differ on purpose: what stays is chosen by what the paragraph has to show.

*A value that stands only in the text* (a trigger turn-on with no table of efficiencies; each value has a statistical uncertainty of 0.3%, and the user asked for fewer exact numbers in the text).

- *Before (invented).* "The trigger efficiency is 61.37% at 30 GeV, 98.92% at 60 GeV and 99.41% at 80 GeV, where it exceeds the 99% that the analysis requires."
- *After (invented).* "The trigger efficiency rises from about 61% at 30 GeV to 98.92% at 60 GeV and exceeds the 99% that the analysis requires at 80 GeV."

This shows case 2, a value that stands only in the text, under exception (b): it may be said in words, because the user asked for fewer exact numbers and the digits that go are finer than the uncertainty. The report marks 61.37% and 99.41% "no longer printed exactly anywhere" and quotes the words that replaced them, so that the authors can restore them. The value 98.92% keeps its digits: it lies just below the required 99%, and "about 99%" would turn a value that misses the line into one that meets it.

## 11. The opposite failure: a claim that cannot be checked

The corpus has this too, and it was judged a fault each time.

- W_NONHELICAL lets adjectives stand for table values: "and are quite poor" [W_NONHELICAL:268] is said of efficiencies given only in a table, "strong" covers 0.475 to 0.626, and abstract, discussion and conclusions hold no numeral.
- W_UNCERT never sizes its gain: "the uncertainty aware classifier maintains its ideal performance while the baseline classifier becomes less powerful." [W_UNCERT:414] No width or interval is in text or caption.
- W_TRACK never quantifies "more precise"; W_CHARM gives no value of its gain for the current tagger; A_PROC reads no figure.

All seventeen still give at least one performance number in the running text with its condition, the conditions of the test, and for every comparison the baseline by name and the direction. What every results float needs in the prose is its sign or trend against the named baseline and its cause; a value from it only where the reading is a size, one or two at most and often none (96 of 142 floats give the prose no number); and the headline needs its size as a number (judgement, on the evidence of this section and section 3).

One test covers both failures. For each result that the section claims, can a reader who has only the paragraph, without the float, say how large it is and against what? If not, the size is missing: take it from the draft's own values, never from a plot. If the paragraph says it eight times, the other seven are candidates to leave the sentences under `SKILL.md`, "What never changes".

## 12. The results pass

Run this pass after the architecture pass and before the voice pass, on the results sections, the abstract, the conclusions and the captions. Which values may leave the prose is set in `SKILL.md`, "What never changes", and how far the pass may rewrite in `SKILL.md`, "How far a polish goes". When only part of a paper is in hand, first read the abstract, the conclusions and every table and caption that the part cites; until you have them, treat every value as standing only in the text.

1. **Inventory.** List every quoted value with its unit, uncertainty, condition and hedge, and where else it stands: a table or caption with the same digits and uncertainty, a figure that prints it, or nowhere. Section B of `scripts/paper_check.py` gives the values per paragraph and per caption. This list is also the reference for the comparison at the end.
2. **Headline and reference.** Name the headline numbers. For each, find its reference (a requirement, or a baseline on the same sample and settings) and its condition. A headline without a stated reference is a question for the authors. Where the reference is a relative requirement whose other outcome the draft does not state, keep the requirement before the outcome (section 5).
3. **Yardstick and reference point.** The metric is defined before its first value, and a baseline, a known answer or a validation stands before the headline (`architecture.md`, section 5).
4. **One reading per float.** Each results float has a pointer and a reading: what to look at, its sign or trend against the named baseline, and its cause; a value from it only where the reading is a size. Build a missing reading only from what the draft states. From a table you may state the sign or the rank that its cells show, marked in the report as a reading to check; from a plot, use only what the text or the caption says, and otherwise ask. A cause that the draft does not give is a question for the authors.
5. **Thin the lists.** In a full polish, apply the repair of section 10 to each paragraph that its test selects; in a light edit the values stay, and the repair is proposed in the report. A paragraph whose many values are settings, cuts or scan coordinates stays.
6. **Uncertainties to floats, verdicts to prose.** In a full polish a value leaves a sentence, or loses its uncertainty there, only as `SKILL.md`, "What never changes", allows, and the sentence then says what the uncertainty decides; in a light edit values stay in the prose. The headline keeps its exact form. A difference whose verdict cannot be rebuilt from the values printed beside it keeps its own uncertainty (section 5). Where the uncertainties contradict the wording of a claim (a "degrades" between two values that agree within their uncertainties), leave both values with their uncertainties in the sentence and ask.
7. **Comparison forms.** Each comparison names the baseline and the direction and uses one form: a factor, two values side by side, or a relative change with both end points. No number is given as a factor in one place and a percentage in another, and words of identity stand only for identical values.
8. **Recompute.** Work out again every derived statement (a difference, a ratio, "one third", "N times its uncertainty") from the values in the floats. Report one that does not follow, and one value that stands for two different quantities. A word of size that you derive yourself goes into the report with its arithmetic.
9. **Captions.** Open each figure, where you have it, before you edit its caption or its pointer, and check that the caption matches what is drawn. Each caption opens on what is plotted and gives conditions, keys and panels. No finding is added; one that is present is handled as section 7 says.
10. **Headline consistency.** Abstract, results and conclusions carry the same digits, rounding, baseline word and condition (section F of the checker). A disagreement is reported and left.
11. **The test without the float.** Read each results paragraph alone and apply the test of section 11.
12. **Stop.** The pass is finished when every float has a reading, every selected paragraph has been reread, and the test of step 11 holds; what counts as finished at each depth is set in `SKILL.md`, "How far a polish goes". When the user named a fault, such as a list of numbers, that the tests of this file do not find, say in the report what they find instead and repair that; do not remove values that have earned their place to satisfy the wording of the request. Do not thin a paragraph to reach a density, and do not add a number that the draft does not state. Then run `python3 -I -B scripts/paper_check.py --diff OLD.tex NEW.tex` and account for every line of section G.

**Report:** each value that left a sentence or was said in words, with the place where its exact value stands or the words "no longer printed exactly anywhere"; each claim that replaced a value, with the words chosen for its strength; each word of size that you computed, with its arithmetic; each table row or column proposed; each finding left in, or moved out of, a caption; and the questions for the authors (a missing reference, cause, condition or uncertainty; numbers or statements that disagree; a requirement whose outcome is not stated).

**What not to do.**

- Do not change the value of a number, and do not let a value leave the prose except as `SKILL.md`, "What never changes", allows; no value disappears without a line in the report.
- Do not round a value across a line on which a verdict depends, and do not turn a clear effect into a hedged one or a marginal effect into a plain one when a value leaves the sentence.
- Do not add a difference that the draft does not state, and do not introduce "percentage points" into a draft that does not use them.
- Do not supply a mechanism, a requirement, a baseline or an outcome that the authors have not given.
- Do not end a results paragraph on a moral, and do not leave a float with a bare pointer.
- Do not strip the prose bare: every results float keeps its sign or trend against the baseline and its cause, and the headline keeps its size.
