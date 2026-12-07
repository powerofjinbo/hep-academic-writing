# Architecture: how a physics paper is laid out

Read this file when you plan or outline a paper, when you write or repair a title, an abstract, an introduction, a method section, a results section or the conclusions, and when a draft is hard to follow or has no story. It holds the skeletons of seventeen papers by genre, the order of jobs inside each part, how sections and paragraphs open and close, the devices that keep a reader oriented, symptoms with their repairs, and the architecture pass.

**Evidence.** Seventeen papers: twelve of the Whiteson group (W: six machine-learning method papers and six search or phenomenology proposals, named in section 2) and five documents led by Frankenthal (F: a detector paper, A_SAC, and a proceedings contribution, A_PROC, in his own voice; two letters without headings, A_IDM and A_ETA, and a review with many writers, A_SCOUT, edited by the CMS Collaboration). Eras: *early* papers were written before a language model could have helped (A_SAC 2018, A_PROC 2019, W_UNCERT and W_TRIBOSON 2021); the *letters* are A_IDM and A_ETA (2023); *middle* papers are W_TOP, W_MONOW, W_MUONISO, W_QUIRK, W_CALOSIM and A_SCOUT (2023 and 2024); *late* papers are W_TRACK, W_HNL, W_NONHELICAL, W_TIME and W_CHARM (2025 and 2026). A habit is called established only if the early papers or the letters show it. Word shares and paragraph openers are tool counts (the counting code of `scripts/paper_check.py`), good to a few per cent. Role maps and the classes of first and last sentences are hand classifications made while reading the papers for this skill ("by reading": sixteen papers in full and A_SCOUT in part, 59% of its words); where a passage is said to have been judged a weakness, that is a judgement made on this reading, not a count. Quotes are verbatim LaTeX in double quotation marks, cited [TAG:line]; `corpus-and-measurements.md` names the source file of each tag, and "[...]" marks a cut. Every range describes what was found. None is a quota, and no sentence is moved to bring a count nearer a corpus median.

**What the dates change.** Skeletons, introduction roles, the order inside method and results sections, paragraph openers and locator rates are the same in early and late papers. Three things appear only from 2024 on and are not offered as practice: a section that ends on a promise or a moral, conclusions that open by restating the problem, and (in one paper) appendices as long as the main text. A paragraph that ends by restating itself is rare in the early papers and more frequent in the letters and later (section 6). It is attested, but it adds nothing: write none, and in a polish treat one as the voice pass says (`voice.md`, section 9).

## 1. The story, the title and the abstract

**The story sentence.** Before you touch the layout, write the paper's story as one sentence: what was done to what, by which means, with which result, against which reference, under which condition. This is an instruction of the skill and not a count. Its reason is what happens without it: six of sixteen papers let the headline change form between abstract, body and conclusions (section 9), and a reader who compares the three places then doubts all of them. If the authors' material lacks one of the five parts, ask for it or leave a visible placeholder such as [reference?]. The reference is a requirement where the work has one and otherwise a baseline run on the same sample and settings (`results-and-figures.md`, section 5).

**The contrast.** Name in plain words, before any formalism, the one assumption or trade-off of the usual approach that the paper changes, and let one key word for it return in the abstract, the method, the main result and the conclusions, so that a reader who opens any of them meets the same claim. This is judgement carried over from the earlier W skill. In W_TRACK the usual fit optimizes "a proxy based on the distance between the track and the hits" [W_TRACK:131], and the word "proxy" returns in the introduction, the background section and the results.

**Title** (counted on the seventeen titles). The W titles have 4 to 10 words in 11 of 12; W_HNL has 18, a goal and three tasks joined by a colon. Eight are noun phrases and four open on a gerund ("Finding", "Characterizing", "Learning to" twice). All five F titles open on the act: "Searching for", "Characterization and Performance of", "Search for", "Observation of", "Enriching". None of the seventeen is a question, none carries a result number, and one has a colon. A title promises what the paper must deliver: "Precise", half of the title of W_TRACK, is never given a number in its text. The journal adds its own limits (`journal-style-aps.md`).

**Abstract** (by reading the seventeen abstracts; sizes by the tool).

| | W (12) | F (5) |
|---|---|---|
| Opens on the field or the standard approach | 9 | 0 |
| Opens on the work, its object or the host experiment | 3 (W_HNL, W_MUONISO, W_TRIBOSON) | 5 |
| Says what the usual approach lacks or costs | 9, eight of them on a turn word (However 4, but 3, yet 1) | 0; A_SAC states the requirement instead |
| States the aim with "we" | 9; "This work" or "This paper" 2; passive 1 | 2 (A_PROC, A_SAC); the three CMS abstracts are passive |
| Sentences; words | 4 to 10; 100 to 230 | 4 to 6; 74 to 174 |

Two orders of jobs result. The W order is a funnel: the field or the usual approach, described by how it works; its limit in one short sentence; the aim; the means; the result with its reference; sometimes what follows. "However, no dedicated search for dijet resonances containing charm-tagged jets has been performed." [W_CHARM:34] is such a limit, in 13 words. The F order starts from the object: what it is and what it is for, what is reported, the requirement or reference, the measured values with their conditions, and one closing sentence. "The crucial requirement is a timing resolution of less than 200 ps" [A_SAC:116] stands one sentence before the result that meets it. About half of the W abstracts end on the result and half on an implication. How many values an abstract carries is treated in `results-and-figures.md`, section 6.

Default for a paper by a few authors in a Physical Review journal: open on the task, give the limit of the usual approach as a mechanism, then the aim with "we", the means, and the result with its reference and condition. Keep an opening on the object when the draft has it and the paper reports a device or a measurement. A caveat on which the headline depends goes into the abstract as a condition (section 8).

*What changed from the two earlier skills.* One taught seven fixed moves that begin with context; the other taught that an abstract never opens on the field. Each described its own group, and over seventeen papers both orders are sound.

## 2. Skeletons by genre

Percent of main-text words (tool). "None" means the paper has no such section.

| Method paper | Intro | Background | Data | Method | Results | Discussion, conclusions |
|---|---|---|---|---|---|---|
| W_UNCERT (2021) | 21 | none | none | 16, plus 11 on the yardstick | 42 in two example sections (results prose 8) | 10 |
| W_MUONISO (2023) | 23 | none | 24 | 33 | 13 | 6 |
| W_QUIRK (2024) | 15 | 7 | 16 | 13 | 37 | 11 |
| W_CALOSIM (2024) | 16 | 21 | 18 | 25 | 14 | 6 |
| W_TRACK (2025) | 14 | 17 | 4 | 22 | 31 | 12 |
| W_NONHELICAL (2025) | 14 | none | 24 | 16 | 36 | 11 |

| Proposal | Intro | Model | Sensitivity estimate (method) | Reading of the results | Conclusions |
|---|---|---|---|---|---|
| W_TRIBOSON (2021) | 8 | 25 | 17 | 44 | 5 |
| W_TOP (2023) | 18 | 17 | 45 | 12 | 8 |
| W_MONOW (2023) | 13 | 22 | 30 | 26 | 7 |
| W_HNL (2025) | 23 | 10 | 24 | 30 | 13 |
| W_TIME (2026) | 9 | 14 | 58, method and results case by case; 7 on backgrounds | (in the 58) | 12 |
| W_CHARM (2026) | 13 | none | 30 | 47 (results proper about 12) | 11 |

The detector paper A_SAC gives 12 to the introduction, 3 to the device, 17 to design choices, 23 to simulation, 14 to the test beam, 7 to reconstruction, 20 to performance (one subsection per measured quantity) and 4 to conclusions. The letters, by paragraph group: A_IDM introduction 27, detector and samples 11, selection and background 45, uncertainties 3, results 10, summary 4; A_ETA introduction 14, detector and triggers 18, selection and the peak 16, simulation and checks of the peak 24, efficiencies and uncertainties 21, result 2, summary 6. A_PROC has no conclusions.

What the skeletons share:

1. **Order follows dependence.** Each section uses only what earlier ones built: problem, data, method, results in a method paper; model, selection, meaning of the limits in a proposal; the order of the work in A_SAC. The reader never has to hold an unexplained object.
2. **Set-up outweighs results.** Results take 8 to 37% of a method paper. The three tracking papers (31 to 37%) build them as a ladder of short subsections; the other three give them one to four paragraphs, which was judged a weakness on reading. The low end is not a model.
3. **The results section is named for its content.** Only 2 of 15 headed papers have a top-level "Results". The others name the quantity or the case: "Performance", "Detector performance", "Interpretation", "Time-dependent resonances".
4. **No collecting sections.** Of 187 headings, none is "Limitations", "Related work" or "Outlook".
5. **Appendices are a W habit** (8 of 12, early W_UNCERT among them; none in F).
6. **In a proposal the model is a vehicle.** The six W proposals give the model between none and a quarter of their words. The model section says once which of the model's features the results use and how far the results reach: "Whatever the origin of this interaction, we use the time-modulation that it predicts" [W_TIME:187]. Model detail that no result uses is a candidate to cut, which in a polish is proposed to the authors (judgement, carried over from the earlier W skill).

## 3. The introduction

The roles, in their common order: territory, status quo (how the usual approach works), gap, enabler (why now, or why here), contribution, preview, roadmap.

| Role | Count | Notes |
|---|---|---|
| Opens on the field or problem | 16 of 17 | A_PROC opens on the object |
| Explicit gap | 16 of 17 | the last sentence of the status-quo paragraph in five papers, a paragraph of its own in five |
| Enabler | 13 of 17 | absent in W_TRACK, A_SAC, A_PROC, A_SCOUT |
| Contribution opened by "In this paper / Letter / report, we" | 14 of 17 | W_NONHELICAL: "In this paper," with a passive; W_MUONISO: "We propose"; A_PROC: none |
| Preview of the result | numbers 6, words 4, none 7 | numbers in early W_TRIBOSON and both letters, so established |
| Roadmap paragraph | W 12 of 12; F 1 of 5 | in F only the 37,000-word review |

The introduction has one paragraph (A_PROC) to eleven (W_HNL), and five paragraphs in six of the W papers. In the W papers each paragraph has one role; the letters fold several roles into a few long paragraphs. The gap is one plain sentence at a paragraph edge: "However, the fitting problem has received significantly less attention." [W_TRACK:141].

**How the funnel is built.** Four moves recur.

- *Credit the nearest work, then name the one thing it left open.* A narrow gap can be checked: "ATLAS studied the $t\gamma$ final state~\cite{ATLAS:2023qdu}, but did not examine the invariant mass of the system." [W_TOP:129].
- *Give the reason for the gap, then what has changed.* This answers the silent question of why nobody did the work before: "Historically, charm identification was too inefficient" [W_CHARM:47] is followed by "However, dedicated charm taggers have since improved substantially" [W_CHARM:49].
- *State the contribution once, with a plain verb and the nouns of the gap.* Several items may be numbered inside the sentence, as in "In this paper, we (i) model current charm-tagging performance in a dijet resonance search to predict the charm-tagged background" [W_CHARM:55]. A_SAC adds the means: "In this paper we evaluate the performance of a prototype of the SAC with a test beam done at LNF" [A_SAC:155].
- *Open each paragraph on what the last one left.* "The limitation is that data are not labeled as prompt or not-prompt" [W_MUONISO:54] is answered by "We propose to overcome this limitation with {\it weakly supervised} learning." [W_MUONISO:56].

**Variants.**

- *A thesis against the status quo.* Early W_UNCERT describes the usual methods fairly, gives two numbered objections, then writes "We advocate for the opposite of decorrelation." [W_UNCERT:71].
- *Short steps to one purpose sentence.* A_SAC goes from the open problem to the device in six paragraphs of two to four sentences. It opens on what is established set against what is not ("many lingering questions remain that the SM cannot yet explain" [A_SAC:136]) and ends on six requirements, (a) to (f), against which each result is later closed.
- *Why the neighbours miss the signal.* A_IDM says what each kind of earlier search relies on: "Some analyses rely on the detection of dimuon resonances" [A_IDM:57].
- *The easy case before the hard one.* "Of course, HNLs may be discovered with significantly fewer events." [W_HNL:72] opens the paragraph that motivates the new idea.
- *Letters.* Two or three long paragraphs; the contribution opens the second.

**Roadmap.** It is a W habit of every date and not a rule of the field. At least four W roadmaps disagree with their paper (W_TOP promises results that never come; W_NONHELICAL cites one section twice), so a roadmap that is kept has to be checked against the headings. A clause serves the reader best when it says what a section shows, as in "we show that these same measurements may be used to determine if an HNL is a Majorana or Dirac fermion" [W_HNL:82]. Default for a short paper: keep a roadmap the draft has, after checking it; when drafting, write at most two sentences, or none where the headings give the order.

## 4. The method section

The parts, in the order the corpus most often has them, with the papers that show each. A method section that already works in another order stays as it is.

1. **Purpose or tie-back first** (40 of 74 body sections; section 6).
2. **A map before the parts** (at least 11 of 17): a count, a formula or a list, so that each detail has a place when it arrives. "The total energy deposited in the crystal was reconstructed in three steps." [A_SAC:352]. In W_CHARM, "Predicting the charm-tagged fraction $\kappa$ requires (i) a model of the flavor fractions of the QCD background" [W_CHARM:77] gives the plan of the next two sections.
3. **Definitions at first use** (17 of 17), in apposition, a parenthesis or the sentence after the equation. The slips are terms used early (sPlots in W_MUONISO, used at line 114 and introduced at line 123).
4. **Each choice with its reason in the same sentence** (the rule in all 17; W_MONOW leaves four settings bare). The reason leads or trails: "To satisfy typical trigger requirements~\cite{ATL-DAQ-PUB-2019-001}, the photon must exceed 145 GeV." [W_TOP:246]; "The choice of threshold was made to mitigate the after-pulse ringing which can be seen in the figure." [A_SAC:362]. A cut may carry its price: "while retaining approximately 70\% of the signal yield" [A_IDM:95].
5. **Rejected options, briefly** (at least 7 of 17, early A_SAC and W_TRIBOSON among them): "Several architectures were explored without success." [W_CALOSIM:233], then one sentence per option with its reason.
6. **The yardstick before any result.** All six method papers define the metric before the first result value (early W_UNCERT in a section of its own, three in the lead paragraph of the results). A_SAC uses its requirement list. W_CHARM ends its method on "the crucial metric is their ratio" [W_CHARM:107].
7. **A check in one sentence**, the full test elsewhere: "our machinery recovers the ATLAS limits on the same signal shape~\cite{HEPDATAdijet2019} to within 10\%; see Appendix~\ref{app:stats}." [W_CHARM:105].

**Where an equation stands.** A displayed equation follows the sentence that says in words what is computed and precedes the sentence that says what its values mean (`results-and-figures.md`, section 9, gives the four parts). In the order above, a master formula is often the map of step 2, and the definition of the figure of merit is step 6. The seventeen papers display 0 to 14 equations each (tool; median 6), so sentences carry most of the method.

**Settings.** The main text keeps what a reader needs to judge the result, gathered in one place.

- Generators, versions and object cuts sit in one dense paragraph (104 words in W_TIME). The experimental papers keep every cut value in prose; the set-up sections of A_SAC quote two to three times as many values per 1,000 words as its results.
- Four of the six method papers give two to six training settings in one to three sentences (W_TRACK gives optimizer, learning rate, loss, epochs and batch size in two), with what was tried and dropped: "Regularization techniques such as dropout [...] reduced performance, and were not used." [W_TRACK:276]. W_MUONISO gives none and links its code.
- Early W_UNCERT spends 468 words on five near-identical architecture subsections and 126 on the results they serve. Heavy settings are an old human failing and no mark of machine text.
- No paper states a random seed, a file name, a run label or a checkpoint, and none narrates when a choice was frozen or who recorded what (search over the seventeen sources). That is silence, not a rule against such statements. A statement that bears on the validity of a result, such as a test set used once or comparisons fixed before the test data were seen, is kept as `SKILL.md`, "What never changes", sets out. The one setting that a result depends on stays beside the result.

**Appendices, tables and footnotes.** What the main text does not need goes to appendices (W), tables, citations, public code or HEPData; footnotes are rare (18 in seventeen papers). An appendix is cited where its content is needed, with its verdict, so that a reader who never opens it knows what it showed: "several  variations on these assumptions are also explored in Appendix~\ref{app:scenarios}, and do not qualitatively impact the conclusions." [W_CHARM:162]. Five of the eight W papers with appendices leave one uncited, a slip to repair.

## 5. The results section

These are the parts of a results passage, in the order the corpus most often has them. In a polish, check that the parts are present and that no reference point comes after its headline; a passage that already argues in another order stays.

1. **A reference point first.** 13 of 17 papers put a baseline, a known answer or a validation before the headline (not W_TOP, W_MONOW, W_CALOSIM, A_PROC). "The reconstruction efficiency is 99.9\% and the fake rate is consistent with zero." [W_NONHELICAL:266] is the reference for every later row of that paper.
2. **The headline against that reference:** "the efficiency in our benchmark scenario with 8 detector layers is  $56.3\%$ as compared to 10.2\% for the tracker trained on SM tracks." [W_QUIRK:300].
3. **The cause at once,** in the same or the next sentence (every paper): "Here, the LS method fails to provide an unbiased estimate, because its assumed Gaussian noise model does not accurately describe the data." [W_TRACK:353].
4. **Harder cases as a ladder,** one change per step (at least 9 of 17; early in W_UNCERT, toy then realistic, and in A_SAC, quantity by quantity). W_QUIRK announces one benchmark before the scan: "we begin with a single  characteristic choice of quirk model parameters" [W_QUIRK:274]. A scan is told by regime: "For very large oscillation periods, the result merges with the time-independent result, as it is effectively time-independent." [W_TIME:306]. A new rung opens on what the last one left open: "The above analysis requires knowing the time dependence in advance" [W_TIME:379].
5. **The weak or failed case, stated flat, with its cause:** "Generalization is possible, but not universal or guaranteed." [W_NONHELICAL:335]; "No setting of the adversarially-trained classifier was found to perform well for  datasets with both values of $z$." [W_UNCERT:296]. A disappointing number can open the next step: "To understand this surprising result," [W_HNL:402].
6. **Robustness checks,** each opened by its question and closed by a verdict: "To check whether the observed peak is indeed compatible with the \four decay," [A_ETA:187], closed thirty lines later by "we conclude that other decay modes" [A_ETA:220].
7. **The limit of the result,** last (A_IDM, W_CHARM, W_TRACK).

**Floats.** Each evidence float needs a sentence that introduces it and at least one that reads it. Eleven of 17 papers have a float that is announced and never read, and in four of them (W_TOP, W_MONOW, W_TRACK, A_PROC) it was judged on reading the main weakness of the paper. The entry forms, the reading sentences and the wording of comparisons are in `results-and-figures.md`, sections 3 to 5.

## 6. How sections and paragraphs open and close

**Sections.** First and last sentences of the 74 body sections between introduction and conclusions (letters by paragraph group; by reading).

| First sentence | W (48) | F (26) | Example |
|---|---|---|---|
| Purpose | 18 | 8 | "To estimate single-crystal performance, we measured linearity and energy resolution, using only single-electron events, at different incident electron energies." [A_SAC:374] |
| Bridge from what is in hand | 9 | 5 | "With a model of the jet flavor and momenta in each bin, predictions of the tagged spectrum require a description of the tagging performance." [W_CHARM:149] |
| The object or a definition | 9 | 10 | "The dataset used is the same used to train GAAM~\cite{liu2022geometryaware}." [W_CALOSIM:135] |
| Context, then a turn | 9 | 0 | W_TOP Models; W_CALOSIM Background |
| The result or a figure | 3 | 3 | W_MONOW Discussion; A_IDM results |

| Last sentence | W (48) | F (26) | Example |
|---|---|---|---|
| Verdict or number against a reference | 14 | 10 | "Nevertheless, this separation resolution already meets the PADME tagging requirements." [A_SAC:447] |
| Mechanism | 2 | 1 | W_TIME III and IV |
| Caveat or scope | 6 | 2 | W_TOP Models; A_SAC 6 |
| Hand-off | 4 | 4 | "In the following, we investigate whether these conclusions hold up under a more rigorous statistical analysis." [W_HNL:277] |
| Pointer to a float or appendix | 6 | 2 | W_TOP and W_MONOW method sections |
| A setting or detail; the section just stops | 14 | 5 | W_CALOSIM Results ends on the GPU models |
| Promise or moral | 2 | 2 | "In practice, the mixture-of-experts approach offers an efficient and effective approximation to the full inversion task." [W_TRACK:280] |
| Recap of the section | 0 | 0 | |

- No section recaps itself, and 3 of 74 open with "This section describes". The purpose, the bridge and the object do that job with content.
- F sections open on the object or the purpose, never on general context, and end more often on a verdict (A_SAC 4 of 7, A_ETA 4 of 5). The context opener is a W habit of every date.
- All four promise-or-moral endings are from 2024 and 2025. That ending is not established practice.
- A quarter of the sections stop on a setting. It is common, and it was judged a weakness on reading.

**Paragraphs** (tool; percent of main-text paragraphs; minimum / median / maximum over papers).

| First sentence of the paragraph | W | F |
|---|---|---|
| The thing described is the subject | 30 / 46 / 82 | 49 / 70 / 80 |
| A fronted phrase naming the case ("In the 3-body case,", "For ...,") | 4 / 21 / 37 | 0 / 7 / 16 |
| "We" or "Our" | 0 / 9 / 23 | 0 / 0 / 7 |
| A purpose clause ("To" + verb) | 0 / 4 / 12 | 0 / 5 / 12 |
| "In this paper / section", "This section describes" | 1 / 5 / 14 | 0 / 2 / 6 |
| A connector ("However", "Moreover", "Finally") | 0 / 5 / 7 | 2 / 6 / 13 |
| The float ("Figure N shows", "In Fig. N") | 0 / 0 / 6 | 0 / 7 / 12 |
| A back-link ("above", "so far", "again", "we now") | 0 / 3 / 10 | 0 / 0 / 2 |

A paragraph opens on its subject or its case, so that a reader who skims first sentences still follows the argument. Connectors, floats and backward glances each open only a small share of paragraphs, in early and late papers alike. A connector earns the first word of a paragraph where the logic turns, and a float where the paragraph reads that float. W fronts the case more often and F the thing; both name what the paragraph is about.

Among paragraphs of two or more sentences, the last sentence holds a quoted value in 4 to 41% (median 19), opens with "This", "Thus", "Therefore" or "Overall" in 4 to 35% (median 16; the letters 29 and 35), and points to a float in 0 to 29% (median 11). A last sentence that only restates the paragraph or draws its moral is rare in the early papers (4 of about 205 paragraphs, by reading) and three to four times as frequent later (3 of 34 in the letters, 24 of about 349 in the middle papers, 21 of about 277 in the late ones). The established closer is a verdict that adds a comparison, as in the A_SAC sentence above.

## 7. Orientation

- **A plan sentence at the head of a section** (at least 11 of 17, early A_SAC included): "In this section we describe our radiation damage study, while the other two questions are addressed further below." [A_SAC:241].
- **Explicit locators** ("described above", "below", "as discussed", "so far", "we now", section references outside the roadmap): 0 to 5.1 per 1,000 words, median 2.4. The six papers under 3,500 words stay at or below 2.2; the longer ones run from 1.3 to 5.1; early and late papers do not differ. Locators grow with length, so add one only where a reader would otherwise search.
- **The carried noun.** A section or paragraph opens on what the last one produced: "So far, we have considered what can be learned with FASER2 measurements alone." [W_HNL:412]. In the letters this replaces headings: each paragraph opens with its object as grammatical subject and picks up a noun the previous one left.
- **A count before a list:** "There are two main sources:" [A_PROC:134], then one item each.
- **A fixed grid.** Early W_UNCERT uses its four method names as subsection titles three times, in one order; W_TRACK keeps two noise conditions in one order in paragraphs, panels and table columns. The reader learns the pattern once and then reads only the differences.
- **One name per thing.** All seventeen hold the baseline word fixed ("untagged" 22 times as a word of the prose in W_CHARM, captions and appendices included; "standard" 59 times in the parts of A_SCOUT that were read). At least six W papers let a secondary term drift, a slip each time, because a reader takes a new word for a new object.

## 8. Caveats and validation

**Placement.** In all seventeen a caveat stands where the assumption is made, as one clause or sentence, beside the number it affects. The forms: a flat negative ("No estimate is made of the longitudinal momentum of the $h_D$ boson." [W_MONOW:356]); "for simplicity" (eight uses in seven papers); a parenthesis ("(within the statistical precision of the method)" [A_IDM:134]); or the limit followed by what still holds, as in "The assumption of uniformity is not accurate, [...] Nevertheless, we are only interested in an order-of-magnitude estimate of radiation dose" [A_SAC:245]. W_TRIBOSON states its validity limit once, before any result, and judges each result against it. Where the authors know it, a caveat on a number also says which way the number errs: "Therefore the energy resolution quoted here is only an upper limit to the actual one achievable by PADME, and should be interpreted as a single-crystal SAC energy resolution." [A_SAC:346]. The direction comes from the authors; an editor does not supply it.

**How often.** A minor caveat is stated once. The principal one may appear up to three times, at three scales: a clause in the abstract or introduction when the headline depends on it (W_CHARM, W_HNL), the sentence where it bites, and a sentence or paragraph in the conclusions. Nine of twelve W conclusions name a limitation or concession, early W_UNCERT among them: "Our conclusions are quantitatively sensitive to these assumptions, but survive under the variations we explore." [W_CHARM:326]. No F conclusion states one. A caveat written out in full twice at the same scale occurs in early human text too (A_SAC lines 346 and 406; one sentence pasted into five captions of W_TRIBOSON), and it was judged a fault each time. Default: one full statement where the caveat bites; in abstract and conclusions only the principal caveat, as a clause or one sentence, and none that the body lacks.

**Validation** has four homes: one sentence at the claim with the full check in an appendix (W_CHARM for every ingredient, early W_UNCERT); inline, directly after the thing validated (A_IDM, A_SAC, W_TRIBOSON, W_TIME); the first rungs of the results (W_NONHELICAL, W_QUIRK, W_TRACK); a block between observation and measurement (A_ETA, 17% of the body). The verdict always stands in the main text, and the best say what the check does not show: "The comparison at 13 TeV validates only our simulation against ATLAS, not against the data." [W_CHARM:471].

## 9. Conclusions

- **Size:** 3.5 to 13% of the main text (W median 7.5; F 3.5 to 6), one to seven paragraphs.
- **First sentence:** what was done in 10 of 16, including all five early papers and letters: "We have characterized the performance of a prototype of the Small-Angle Calorimeter in the PADME experiment" [A_SAC:451]. The problem or context restated in 6, all from 2024 to 2026: "The task of track fitting is to most accurately, and without bias, recover the parameters of the helical trajectory of a charged particle." [W_TRACK:434]. "In summary" opens only the two letters; "In conclusion" opens none.
- **Repeated:** the headline number in 11 of 16; five close in words alone. A_SAC and A_ETA repeat the abstract's digits exactly. Six let the headline drift between abstract, body and conclusions, a slip: W_TOP, W_MONOW, W_TRIBOSON, W_QUIRK, W_CALOSIM, and W_TRACK, which keeps its digits but drops "more than" once.
- **Added:** the principal limitation (W); a concession on where the rival approach wins ("there could be cases where reducing the dependence could be beneficial" [W_UNCERT:445]); one wider use. A result number that first appears in the conclusions (A_SAC, W_CHARM) was judged a fault.
- **Last sentence:** outlook in 12 of 16; scope in 2 ("Our result does not replace work by the experimental collaborations, but motivates further study." [W_MUONISO:217]); the claim against the baseline in 2. An outlook has to be concrete: in a commented-out draft of the W_CALOSIM conclusion, a comment macro with the senior author's initials marks vague future-work phrases with `\dw{such as?}` [W_CALOSIM:407], and the published text names two specific extensions.

The order of jobs that follows: what was done, in the present perfect; the headline with the digits, the baseline word and the condition of the abstract; further results in the order of the body; the principal limitation if the headline depends on it; one wider use or a concrete next step. *What changed:* one earlier skill opened its conclusions by restating the problem. Over seventeen papers that opener belongs to 2024 and later, so it is withdrawn as a model; a draft that has it may keep it.

## 10. Symptoms of unclear architecture, and the repair

| Symptom | Test | Repair, and a corpus case |
|---|---|---|
| The reader cannot say what a paragraph is for | Write its job in three words; two jobs fail | Split at the change of job, or let the first sentence name the object or the purpose. One 362-word paragraph of A_IDM holds model, gap, claim, outlook and a data pointer. |
| A section mixes definition, procedure and result | A value precedes the definition of its metric; a term precedes its definition; "(described later)" | Reorder inside the section: purpose, definitions, procedure, check, result. A_ETA line 188. |
| A method is justified after it is used | The reason stands two sentences or a paragraph after the choice | Move the reason into the sentence of the choice, as a leading "To ..." or a trailing "as ...". |
| Settings interrupt the argument | Settings stand between a claim and its evidence | One paragraph of settings, a table or an appendix; in line only the setting the result depends on. W_UNCERT V.A. |
| The results have no home | The headline sits in the tail of a method section or under a heading that does not announce it | Headings untouched: open the results passage with a purpose or a bridge and close it on a verdict. W_TOP; W_CHARM IV. |
| A float is announced and never read | A "shown in Fig. N" sentence with no reading after it | Add what to look at and its cause, from what the draft states. W_MONOW Figs. 3 to 6. |
| A section ends on a setting or a pointer | Read only the last sentence | If the section holds a verdict, a number or a hand-off, let it come last; if it holds none, leave the order and ask. Add no recap. W_QUIRK IV. |
| A caveat is written out twice | List each caveat and its places | The full statement where it bites; elsewhere a clause that points back. A_SAC lines 346 and 406. |
| The map and the text disagree | Compare roadmap, headings and plan sentences | Correct the roadmap, or cut it in a short paper. W_NONHELICAL. |
| The headline changes form | Lay abstract, results and conclusions side by side | One number, one baseline word, the same conditions. W_MONOW; W_CALOSIM. |
| One moral closes several paragraphs | Read the last sentences in a row | Keep it once, where the evidence is. W_MUONISO draws the same moral four times. |

**An invented example.** The study is made up (a gain calibration of photomultipliers with an LED pulser); nothing in it comes from a real paper.

- *Before (invented).* "The gain is monitored to follow each tube over the run period. The pulser was run at 1 kHz. Runs 12 to 31 were used and runs 17 and 22 were dropped. The gain is the ratio of the mean charge to the single-photoelectron charge. A threshold of 0.3 photoelectrons was applied. The runs were dropped because the high voltage tripped. The threshold was chosen to remove dark counts."
- *Repair A (invented).* "To follow the gain of each tube over the run period, we define it as the ratio of the mean charge to the single-photoelectron charge. Pulses below 0.3 photoelectrons are discarded to remove dark counts. Two runs in which the high voltage tripped are excluded; the run list and the pulser settings are given in Table 1."
- *Repair B (invented).* "The gain of each tube is the ratio of the mean charge to the single-photoelectron charge, and it is followed over the run period with a pulser running at 1 kHz in runs 12 to 31; runs 17 and 22 are left out because the high voltage tripped. A threshold of 0.3 photoelectrons is applied to remove dark counts."

Both repairs put the definition before its use and each reason beside its choice, and neither states a fact that the draft lacks. Repair A leads with the purpose and sends the run list and the pulser rate to a table. Those values stood only in the text, so Repair A shows case 2 of `SKILL.md`, "What never changes", under exception (a): a value that stands only in the text gets a home in a table because the authors agreed to one. Without that agreement it is a proposal for the report, and Repair B, which keeps every value in the text, is the edit to make. Which form fits otherwise depends on the section around it.

## 11. The architecture pass

The pass revises the layout of a draft inside the depth that the user asked for: what may move, and how far, is set in `SKILL.md`, "How far a polish goes". Headings, floats and the order of sections and subsections stay at every depth, and a change beyond those limits goes into the report as a proposal. A layout that departs from the habits of this file is not a fault by itself: change it, or name it in feedback, only when you can say what the reader loses.

1. **Reverse outline.** For each paragraph, write its role and its first eight words. Mark paragraphs with two roles or none you can name.
2. **Story and echo.** Write the story sentence of section 1 from the draft. Abstract, preview, results and conclusions should carry the same headline, baseline word and conditions, and the conclusions no new result number. A disagreement is a question for the authors.
3. **Find the yardstick.** The metric, baseline or requirement is defined before the first result value, and the baseline has one name.
4. **Check the section edges** against section 6. A first sentence states the purpose, bridges from what is in hand, or names the object. A last sentence is a verdict, a number against its reference, a caveat or a hand-off. Where a section stops on a setting or a bare pointer and holds a verdict, a number or a hand-off that can come last, move that sentence there; where it holds none, leave the order and ask. Add no recap and no moral.
5. **Check each method section** for the parts of section 4: purpose, map, definitions, procedure with reasons, check. Move a reason to its choice and a definition before its first use. A choice that has no stated reason is a question for the authors.
6. **Gather the settings** into one paragraph per set-up section, and leave no setting between a claim and its evidence. A table for the settings is a proposal for the report, because a value that stands only in the text goes into a table only with the authors' agreement.
7. **Walk the floats.** Each needs a sentence that introduces it and a sentence that reads it, in either entry form, and each appendix a pointer with its verdict. Section H2 of the checker lists floats that are never cited or cited out of order.
8. **Check the results passage** for the parts of section 5: a reference point before the headline, the cause beside it, the failed case stated, each check closed by its verdict. Move a reference point that comes after its headline; do not reorder a passage that already argues.
9. **Caveat ledger.** List each caveat and every place it appears. Keep one full statement where it bites; the principal one may recur as a clause in the abstract and a sentence in the conclusions.
10. **Map check.** Roadmap, headings and plan sentences agree. Add a plan sentence only to a section with three or more parts.
11. **Stop.** The pass is finished when every paragraph has one nameable role, the yardstick precedes the first result, every float is read and every caveat has one full statement; what counts as finished at each depth is set in `SKILL.md`, "How far a polish goes". A paragraph that already does its job stays as it is, and no count is moved toward a corpus median. After any move, reread each pronoun, each "this" or "these" plus a noun and each pointer to a float in its new place. List every sentence that moved, merged or was cut in the report, and compare the inventory before and after (`python3 -I -B scripts/paper_check.py --diff OLD.tex NEW.tex`; section G6 shows the sentences): this pass changes no number, unit, citation, label or equation.

**What not to do.**

- Do not add a section named Limitations, Related work or Outlook unless the venue asks for one, and do not collect caveats at the end.
- Do not close a section or a paragraph on a recap, a promise or a moral.
- Do not add a roadmap, a plan sentence or a locator to reach a rate.
- Do not restructure beyond the depth of the polish; merging or splitting sections and renaming headings are the authors' decisions.
- Do not invent a requirement, a baseline, a reason, a purpose or a statement of what still holds. Ask.
- Do not copy a slip of the corpus: an uncited appendix, a roadmap that disagrees with the headings, a float that is never read, a headline that drifts.
