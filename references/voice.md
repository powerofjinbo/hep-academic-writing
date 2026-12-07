# Voice: prose that sounds as if a physicist wrote it

Read this file when a draft reads as stiff, padded, chopped into short sentences or machine-written, when you polish sentences and paragraphs, and before you draft from notes. It holds the measured rhythm of seventeen papers with real paragraphs, the two ways prose fails, the habits that make text human, an audit of the patterns typical of language models, the protocol register and how the corpus avoids it, the rules for subject, verb, person, tense, hedging and connectives, and the voice pass.

**Evidence.** Seventeen papers: twelve of the Whiteson group (W) and five documents led by Frankenthal (F; his own voice in A_PROC and A_SAC, CMS editing in A_IDM, A_ETA and A_SCOUT). Eras: *early* = first arXiv version before 2023 (A_SAC, A_PROC, W_UNCERT, W_TRIBOSON; 18,207 words), which no language model can have touched; *letters* = A_IDM and A_ETA (2023; 6,284 words); *middle* = W_TOP, W_MONOW, W_MUONISO, W_QUIRK, W_CALOSIM, A_SCOUT (2023 and 2024; 54,689 words, two thirds of them A_SCOUT); *late* = W_TRACK, W_HNL, W_NONHELICAL, W_TIME, W_CHARM (2025 and 2026; 25,767 words). "Established" below means present in the early papers or the letters. The eras also differ in authors and genre, so a difference between them does not prove machine help; it limits what the corpus can certify. Sixteen papers were read in full for this skill and the 37,000-word review A_SCOUT in part (59%); "by reading" marks a count or a judgement made on that reading, and a passage said to have been judged a weakness was judged so there. That reading flagged W_CHARM and one section of W_TRACK as possibly machine-assisted, on the papers' own evidence: W_CHARM acknowledges the use of AI tools to develop code and keeps an unused macro named for a language model and a comment block worded as instructions; the W_TRACK section holds that paper's Unicode punctuation, its one chain of four "This" openers and its benefit clauses. The flag says nothing about who wrote the prose. Rates are per 1,000 words, given as median / maximum over papers, from the counting code of `scripts/paper_check.py` or, where marked (x), from a cruder search of the running text. Quotes are verbatim LaTeX in double quotation marks, cited [TAG:line] (source files in `corpus-and-measurements.md`).

**Every range describes what was found. None is a quota.** A text edited towards the middle of each range would itself show a machine pattern, so no sentence is cut, joined or reworded to move a statistic.

## 1. Rhythm

| | W (12) | F-own (A_PROC, A_SAC) | F-CMS (A_IDM, A_ETA, A_SCOUT) | early (4) | late (5) |
|---|---|---|---|---|---|
| Median sentence, words | 21 to 25 | 19, 20 | 23, 22, 24 | 19 to 21 | 21 to 25 |
| 12 words or fewer, % | 7.2 to 16.5 | 19.4, 15.9 | 9.6, 9.0, 8.8 | 10.1 to 19.4 | 8.5 to 16.3 |
| 30 words or more, % | 19.8 to 34.6 | 11.9, 18.5 | 29.6, 23.0, 28.7 | 11.9 to 28.7 | 22.1 to 34.6 |
| 40 words or more, % | 4.0 to 16.6 | 3.0, 4.7 | 11.1, 8.2, 9.1 | 3.0 to 7.0 | 4.2 to 16.6 |
| Monotony index, % | 17.3 to 25.3 | 31.4, 26.9 | 20.5, 23.1, 22.7 | 21.6 to 31.4 | 18.1 to 22.8 |
| Sentences per paragraph, median | 2 to 5 | 4, 3 | 8, 6, 4 | 3 to 4 | 2 to 4 |

Pooled over each group the distribution is the same: quartiles of 16, 22 and 30 words in W and 17, 23 and 30 in F. Half of all sentences have 16 to 30 words, one in nine has 12 or fewer, and one in twelve has 40 or more. The eras differ mostly in the upper half (median 21 against 23 words, 90th percentile 35 against 39); sentences of 50 words or more are 0.7% of the early papers and 4.1% of the late ones. Two of the four early papers are one writer's own documents, which have the shortest sentences of the corpus, so genre explains part of the difference.

**Physicists do not alternate lengths.** The monotony index is the share of neighbouring sentences in a paragraph that differ by at most three words. It runs from 17.3% (W_MONOW) to 31.4% (A_PROC), median 22.6%. When the sentences of each paper are shuffled 300 times with the paragraph sizes kept, 14 of 17 papers have a real index at or above the shuffled one (difference from −2.0 to +5.6 points, median +1.7), and none lies more than one standard deviation below it. Neighbouring sentences are as alike as chance makes them, or slightly more. Section S of the checker prints the draft's index beside the same index after 300 shuffles of its own sentences. A draft that lies below every shuffle alternates its lengths more than chance does, which is the mark of lengths varied by rule. The repair is not to even the lengths out: find the paragraphs whose lengths go short, long, short, test each short sentence against the five jobs below, and join to its neighbour one that only announces or holds half a claim. If every short sentence does a job, leave the text as it is and say so in the report.

**Where the short sentence sits.** In paragraphs of three or more sentences, the share of sentences with 12 words or fewer is, for first / interior / last position, 17 / 11 / 19% in the early papers, 20 / 13 / 28% in F-own, 14 / 11 / 14% in W and 14 / 8 / 11% in the letters. The edges are preferred mildly, about half of all short sentences are interior, and between 31% and 73% of such paragraphs (median 53%) contain no short sentence at all. A short sentence in every paragraph, or always at the end, is not the practice. By reading, the short sentence does one of five jobs and never serves as a punchline (sentence lengths of its paragraph in brackets):

- a thesis, first: "We advocate for the opposite of decorrelation." [W_UNCERT:71], in [7, 17, 23, 28];
- a verdict, late: "Given PADME's relatively low beam energy, this light yield is unacceptably small." [A_SAC:211], in [17, 20, 15, 12, 15];
- a bare fact on which the argument turns: "Thresholds are typically lower for those triggers." [W_MONOW:387], in [47, 28, 20, 36, 24, 15, 7, 25, 16, 42];
- a name or hinge in mid-paragraph (the five-word sentence that names the standard triggers at A_ETA line 90, in [9, 29, 23, 23, 5, 39, 17]);
- a decision: "Therefore, we take the narrow width approximation as justified." [W_TRIBOSON:751].

Many paragraphs need none of these. Do not add a short sentence for effect, and do not lengthen one that does such a job.

**Two real paragraphs.** The first rejects an option, in five sentences of 17, 20, 15, 12 and 15 words; each adds a number or a judgement, and the short one is the verdict: "The disadvantage of the R9880U-110 PMT, however, is that its small dimensions limit single-PMT light collection efficiency. Without employing the two-PMT solution, a single R9880U-110 PMT has a cross-sectional area of only 5.5\% the crystal transverse dimensions. Even coupling two of them provides only 11\% of geometric acceptance, while doubling the cost. Given PADME's relatively low beam energy, this light yield is unacceptably small. Nevertheless, for higher energy applications, the two-PMT setup could be an interesting solution to explore." [A_SAC:211]. The second reports a result in [12, 22, 29, 23]: a short sentence gives the outcome ("In the skewed noise model, the difference in the approaches becomes apparent." [W_TRACK:353]) and each later sentence adds a cause.

**Flat paragraphs are normal.** [18, 18, 15, 16] derives a detector from a physical argument (A_PROC line 102); [28, 34, 35, 29, 35] reports results (W_MUONISO line 166). Up to 24% of a paper's paragraphs span 8 words or fewer from the shortest to the longest sentence.

**How long sentences are built.** Sentences of 35 words or more are 11% (early) to 17% (late) of all sentences. The median long sentence holds no subordinate clause in the early, letter and middle papers and one in the late papers; three or more occur in 6%, 0%, 1% and 4% of them. Length comes from coordination (", and", ", but", ", while" in 37 to 47%), a parenthesis (27 to 61%, highest in the letters), a fronted clause (18 to 37%), a real list or a semicolon. The frame is one main clause, reached early, plus one reason, condition or consequence:

- "We do not account for effects from the PMT itself, but those should be of second order and so this procedure at least allows the relative comparison of different crystal lengths." [A_SAC:282]
- "Such a fitter requires information not usually present during track fitting, so cannot be used in experiments, but gives an upper bound on what might be achieved through extremely effective optimization." [W_TRACK:255]
- "The muons are too soft to pass the trigger selection, so at least one energetic jet is required to boost the DM particles and enhance the \ptmiss spectrum." [A_IDM:94]

**Paragraph lengths are uneven.** Per paper, 0 to 23% of body paragraphs have one sentence, 29 to 68% have three to five, and 0 to 35% have nine or more. One-sentence hand-offs stand beside arguments of 260 words (W_MONOW line 387) and 320 words (W_HNL lines 492 to 497). The two letters, with six to eight sentences per paragraph, are the most even.

## 2. The two failure modes

**(a) Bloated, rigid prose.** Signs that can be counted: the main verb after word 15; "allows the" or "is accomplished through" plus a noun of action; three or more "of" in a row; a passive in every sentence of a paragraph; a noun stack of four or more. Real papers go this far in about one sentence in fifteen to twenty (W_TOP, W_CHARM, W_UNCERT, W_TRACK, W_MONOW; by reading), in 6 of 63 sentences of A_PROC and in four or five of 130 in A_IDM. It clusters in three places: the edges of the paper (abstract, first and last paragraphs), section openers, and sentences about statistics or fits (in A_ETA a 57-word fit sentence reaches its verb after 44 words). Two of the worst cases: "A measure of the pipeline's ability to recover physically motivated signals is provided by this Section." [W_NONHELICAL:427]; "When comparing the \met+$W'$ channel to the jet+$W'$ channel, considerations on the effect of the trigger have to be made." [W_MONOW:387]. The inflated variant ("stand poised to elevate not only the quantity but also the caliber of data" [A_SCOUT:2066]) is confined to the opening and closing paragraphs of A_SCOUT.

Repair: find the actor and the verb, put them first, and give the rest as one reason. An invented example (a cosmic-ray test stand for drift tubes; nothing in it is real):

- *Before (invented).* "The determination of the drift-time resolution was accomplished through the utilization of a fit of the residual distribution."
- *Repair A (invented).* "We fit the residual distribution to obtain the drift-time resolution."
- *Repair B (invented).* "The drift-time resolution is obtained from a fit to the residual distribution."

Repair A names the authors' action and suits a step they chose; repair B makes the quantity the subject and suits a definition. Neither adds a fact. The choice follows what the sentence is for. A second invented pair (a made-up sensor test): "The determination of the depletion voltage was performed through the application of a two-line fit to the capacitance curve." becomes "We determined the depletion voltage from a two-line fit to the capacitance curve."

**(b) Choppy prose.** The sign is three or more consecutive sentences of 14 words or fewer in one paragraph (section E(b) of the checker lists them). The corpus has 0 to 4 such runs per paper, holding 0 to 7.8% of the sentences (median 0.7%), and eight papers have none. The runs sit in roadmaps (four W papers) and in inventories of cuts, settings, steps or pointers. Argument is not written this way; the two exceptions are in W_NONHELICAL, where an argument ends on three short sentences. A choppy passage from a late paper: "An electromagnetic calorimeter stops electrons and photons and measures their energies. A hadronic calorimeter measures the energy of charged pions and distinguishes them from muons." [W_HNL:184].

Repair: join a fact to the step it belongs to, with "and" or ", which"; use a semicolon only between two parallel steps. A causal word ("so", "as", "because") is a claim of its own: use it only where the draft states the link or no other reading is possible, and list each one you add in the report for the authors to confirm. Do not join two unrelated facts to raise a median. An inventory of cuts, settings or steps may be gathered into one or two sentences with commas and "and", with no causal word between its items. Invented example, same test stand:

- *Before (invented).* "The tubes are filled with Ar/CO2. The pressure is 3 bar. The gain is set by the high voltage. We scan it in five steps."
- *Repair A (invented).* "The tubes are filled with Ar/CO2 at 3 bar, and we scan the high voltage, which sets the gain, in five steps."
- *Repair B (invented).* "The tubes are filled with Ar/CO2 at 3 bar. The high voltage, which sets the gain, is scanned in five steps."

The draft does not say why the voltage is scanned, so neither repair writes "so": the link would be a new claim. A second invented pair, from the same sensor test as in (a): "The sensors are cooled to -20 °C. The bias is raised in 10 V steps. The current is read after 5 s. This lets it settle." becomes "The sensors are cooled to -20 °C and the bias is raised in 10 V steps; the current is read after 5 s, which lets it settle." Every value stays, and the purpose that the draft states is kept without a new causal word.

## 3. The habits that make the text human

Counts are papers out of 17 unless stated. Each habit except (g) is attested in the early papers.

**(a) Physical reasoning in plain words** (17 of 17). The particle or the signal is the subject and does something: "If a positron radiates a photon, it will lose energy and bend more sharply under PADME's magnetic field." [A_PROC:102]; "The $T$ mass resolution is similar to that in the hadronic mode, as the lepton is well measured but the neutrino is unmeasured." [W_TOP:301]; "the nearby nucleus imparts a momentum kick to the system and increases its total invariant mass" [A_ETA:214].

**(b) Estimates and orders of magnitude.** "Order(s) of magnitude", "of order" or an O() symbol occurs in 9 of 12 W papers and 3 of 5 F documents, "a factor of" in 8 of 17, "roughly" in 9 of 17. The estimate says how good it needs to be: "Nevertheless, we are only interested in an order-of-magnitude estimate of radiation dose" [A_SAC:245]; "each $Z$ boson must pay the price of a few percent branching fraction which cuts down on the total signal" [W_TRIBOSON:838].

**(c) A reason attached to each choice** (17 of 17, in the same or the next sentence). A fronted purpose clause opens 1.1 sentences per 1,000 words in both groups and is present in every paper. A trailing reason serves as well: "We choose this benchmark as it displays an oscillation length in the region of interest" [W_QUIRK:274].

**(d) Candour about what failed or is not known.** Words of failure or weakness (fail, poor, struggle, without success, degrade, weaker, worse) occur in 11 of 12 W papers (0.66 / 1.58) and 3 of 5 F documents. The admission is made once, flat, with its cause: "The choice of a Landau fit was empirically driven and not based on underlying physical processes." [A_SAC:282]; "Several architectures were explored without success." [W_CALOSIM:233]; "The concrete sensitivity to these extra models will be determined soon." [A_PROC:188].

**(e) Judgement words and dry understatement.** Degree words (somewhat, slightly, modestly, marginally, quite, fairly, relatively, reasonable) run at 0.94 / 1.66 in W (11 of 12 papers) and 0.30 / 0.88 in F; intensifiers (very, extremely, highly, strongly) at 0.93 / 2.35 in W and 0.73 / 1.76 in F. A text with neither has been scrubbed; in feedback, name the absence, and in a polish add none, because a degree word sizes the authors' claim. The judgement stands beside its ground: "which comfortably meets the \SI{200}{\ps} timing requirement" [A_SAC:421]; "First, systematic uncertainties often involve guesswork" [W_UNCERT:69]; "This demonstrates some significant but imperfect ability to generalize." [W_QUIRK:360].

**(f) Concessions.** In the early papers they are "Nevertheless," plus the verdict (A_SAC, five times), a While, Although or Though clause (W_UNCERT 6, W_TRIBOSON 4; all 12 W papers open sentences this way, 0.82 / 2.62), "As expected", "actually" and "but" (1.4 to 1.9 per 1,000 words in every group). Three phrases often named as human are not attested early: "Of course" occurs 6 times in four W papers, none before 2023 and none in F; "in principle" 16 times in eight papers, none before 2023; "In practice" 12 times in seven papers, one of them early (W_UNCERT). They are a habit of this group's recent papers ("Of course, for $g_{\gamma,g}^3 \ll g_{\gamma,g}^{1,2}$, a dijet search will be the more sensitive channel." [W_TOP:197]). Use "Of course" only where a reader would raise the objection it grants, and "in principle" only where the obstacle in practice follows.

**(g) Questions.** One paper of 17, with two (W_CHARM, 2026, the flagged paper). Questions are not a habit of the corpus; do not add any.

**(h) Parentheses.** Asides longer than one word run at 0.96 / 2.88 in W and 2.71 / 7.35 in F (A_SAC 5.9, A_IDM 7.4). They hold a definition, a specification or a short honest qualifier: "(but more expensive)" [A_SAC:155]; "(from the old L3 experiment at LEP)" [A_PROC:86]; "(within the statistical precision of the method)" [A_IDM:134]; "(or refute)" [W_MUONISO:114].

**(i) The occasional informal word,** a few per paper, each a physical picture and never chat: "soak up" [W_TRIBOSON:141], "a concoction of synthetic data" [W_UNCERT:67], "shoots below" [A_SAC:362], "rear its head" [W_TIME:178], "wiggles are statistical" [W_TIME:363].

**(j) Variation in how results are introduced.** No paper uses one sentence frame throughout. "We find / see / observe" occurs at 0.46 / 1.71 in W and in one F document. The other forms: the figure as subject ("\cref{fig:peak_linearity} shows" [A_SAC:383]), the condition first ("In the Gaussian noise model, both methods show no bias, as expected" [W_TRACK:315]), the bare copula ("The reconstruction efficiency is 99.9\% and the fake rate is consistent with zero." [W_NONHELICAL:266]), the passive observation ("A clear peak is observed" [A_ETA:158]). The counter-case reads as a table recited: one frame, "an AUC of X and a signal efficiency of Y", five times in one passage of W_MUONISO. Do not rotate frames to hide such a list: parallel cases may keep a parallel form, and one frame that carries five results in a row is a number list, repaired as `results-and-figures.md`, section 10, describes.

## 4. Audit of language-model patterns

Tool counts unless marked (x) for a cruder search or (r) for reading. The counts are good to the order of magnitude only: the tool sees a participial tail only in the last third of a sentence, counts concessions among antitheses and list colons among colons. The letters column gives A_IDM; A_ETA.

| Pattern | W med / max | F med / max | early med / max | letters | late med / max | Verdict |
|---|---|---|---|---|---|---|
| Questions | 0 / 0.39 | 0 / 0 | 0 / 0 | 0; 0 | 0 / 0.39 | not used (one late paper) |
| Rhetorical triplets (r) | 0 clear in 11; about 4 in W_HNL | 0 clear | 0 | 0; 0 | (not counted) | not used; threes are inventories |
| Stacked hedges (r) | 0 to 3 per paper | 0 to 1 | 0 to 1 | 0; 0 | 0 to 3 | rare; attested early |
| "First, ... Second, ..." | 0 / 0.24 | 0 / 0.05 | 0.07 / 0.20 | 0; 0 | 0 / 0 | rare; for two or three real reasons |
| "not X but Y"; "not only ... but" | 6 uses in 3 papers; 1 | 3; 2, all A_SCOUT | 0 uses | 0 uses | 6; 1 | none in the early papers or the letters |
| -ing tail ", highlighting / underscoring / demonstrating ..." (x) | 0 / 0.53 | 0 / 0.35 | 0 / 0 | 0; 0.35 | 0 / 0.53 | a tail on importance only from 2023 on; a factual one in a letter (A_ETA, line 142) and in an early caption (A_SAC, line 379) |
| "plays a crucial role"; "It is worth noting" (x) | 0 / 0.21; 0 / 0.17 | 0 / 0.11; 0 / 0 | 0 / 0 | 0; 0 | 0.16 / 0.21; 0 / 0.16 | none in the early papers or the letters |
| "Additionally," as opener (x) | 0 / 1.03 | 0 / 0.19 | 0 / 0 | 0; 0 | 0.21 / 1.03 | none in the early papers or the letters; 18 uses later |
| "rather than" | 24 uses | 1 use | 1 use (0.05) | 0 uses | 12 uses, all W_TRACK and W_CHARM | rare before 2023 |
| "This suggests / demonstrates / highlights ..." as opener (x) | 0.10 / 0.51 | 0 / 0.08 | 0 / 0 | 0; 0 | 0.20 / 0.51 | none early or in the letters |
| Dashes as punctuation | 0 / 0.71 | 0.08 / 1.48 | 0.10 / 1.48 | 0; 0 | 0 / 0.64 | rare; none in 11 papers |
| Colon followed by a clause | 0.18 / 1.38 | 0.43 / 2.23 | 0.40 / 2.23 | 0.29; 0 | 0.34 / 1.38 | used, mostly for lists; a colon that delivers the finding is rare and attested early (r) |
| Paragraph-final moral (r), % of paragraphs | 0 to 13 | 2 to 12 | 0 to 7 | 9 (3 of 34, both letters together) | 4 to 11 | rare; attested early (4 in about 205 paragraphs), three to four times as frequent from 2023 on |
| Signpost openers | 0.47 / 1.44 | 1.39 / 2.23 | 0.59 / 2.23 | 1.47; 1.39 | 1.24 / 1.44 | used; "Furthermore" and "Moreover" occur early |
| Hype words | 1.30 / 3.29 | 1.18 / 2.26 | 0.99 / 1.38 | 1.18; 1.04 | 1.37 / 3.29 | used at about 1; above 2 only after 2023 |
| Participial tail | 1.03 / 2.53 | 1.18 / 4.16 | 0.81 / 1.18 | 1.18; 4.16 | 1.24 / 1.92 | used often, differently |
| "This / These" openers | 2.91 / 5.61 | 3.74 / 4.86 | 3.63 / 3.74 | 4.12; 4.86 | 2.23 / 5.15 | used often, differently |
| Turn openers (However, ...) | 1.39 / 2.36 | 0.27 / 0.35 | 0.40 / 0.74 | 0.29; 0.35 | 1.71 / 2.36 | a W habit, stronger late |
| Semicolons | 1.39 / 4.73 | 0.62 / 1.04 | 1.29 / 2.82 | 0.59; 1.04 | 1.34 / 4.73 | used; W_CHARM is the outlier |
| Parenthetical asides | 0.96 / 2.88 | 2.71 / 7.35 | 1.56 / 5.90 | 7.35; 2.43 | 1.03 / 2.88 | used often (F) |

**Not used.** Questions (one late paper), rhetorical triplets, exclamation marks, contractions and direct address. Write none, and in a polish recast a sentence that has one so that its content stays.

**Rare in every era, the early papers included.** Stacked hedges (at most one per early paper: "suggests that the present setup might be suitable" [A_SAC:451]), a colon that delivers the finding ("SF57 offers a low light yield: in our preliminary tests, we obtained \SI{0.15}{\pe/\MeV}" [A_SAC:169]; "was identified: beam-induced backgrounds." [A_PROC:134]), and a last sentence that restates the paragraph (4 of about 205 early paragraphs; three to four times as frequent from 2023 on, 3 of 34 in the letters). Add none. In a polish keep one that carries content, leave a hedge where it is, and propose in the report, without making it, the removal of a second hedge on the same claim.

**Not in the early papers or the letters, so not certified as human practice.** "not X but Y", "not only ... but also", the -ing tail that comments on importance, "plays a crucial role", "It is worth noting", "Additionally," as an opener, and "rather than" where no two options were on the table. In the early papers contrast is carried by "instead" (0.50 / 1.48), "whereas", "in contrast", ", and not" and "but". From 2023 on the W papers use "rather than" (0.4 to 0.8 in the five middle W papers, 1.2 in W_TRACK and W_CHARM, none in the other three late papers), and by reading each instance opposes two options that were really on the table: "rather than exhaustively catalog them, we take a 50\% systematic uncertainty in our background estimate" [W_TOP:266]. A "not X, but Y" that states a real limit of scope passes the same test: "Our result does not replace work by the experimental collaborations, but motivates further study." [W_MUONISO:217]. Add none of these. In a polish, test each one that the draft has. Keep "rather than" or "not X, but Y" when X is an option or a view that the draft or a cited paper holds, and otherwise state Y alone. Delete the words "Additionally," and "It is worth noting that" and keep the sentence. Replace "plays a crucial role" by what the thing does, where the draft says it; where it does not, leave the phrase and ask.

**Used often, but differently.**

- *Participial tail.* It carries a physical consequence, a number or a specification: ", creating secondary particles that are not well centered with the beam trajectory" [A_PROC:136]; ", reaching a plateau of about 70\%" [A_ETA:237]; in a letter, a physical trend ("highlighting the rapid decrease of the production cross section with \pttwomu" [A_ETA:142-143]). The tail that comments on importance is the machine version: ", underscoring the importance of training in data" [W_MUONISO:166], one of two such tails in that paper, both judged machine-like on reading. Keep a tail that states a fact; delete one that says why the fact matters, or give the consequence as a number when the draft has it.
- *"This" + noun.* The noun names what the previous sentence built ("This categorization", "This estimate"). The longest run is two in 16 papers; the one chain of four is in the flagged section of W_TRACK. Repair a chain by making the thing itself the subject.
- *Hype words.* In the early papers the list scores 0 to 1.4, and most of the words are comparisons ("powerful" eight times) or literal ("robust", "crucial" for a requirement); the one figurative use, "illustrates some key measures of performance underscoring the determination of the optimal PMT" [A_SAC:215], sits in the sentence of that paper judged the stiffest on reading. "delve", "pivotal" and "showcase" occur once each in 105,000 words, all in A_SCOUT. Praise sits in abstract, introduction and conclusions and gives way to "somewhat", "rough" and "reasonable" once numbers appear. When drafting, write the comparison and its number in place of the adjective; when polishing, leave the word and propose its removal in the report.
- *Signposts and colons.* "Furthermore," and "Moreover," exist early (8 uses in 18,000 words), and the reading of A_PROC judged them filler there, so add none. A colon introduces a list, an equation or named objects, and in the two own-voice documents it twice delivers a finding (quoted above); that use is rare, so add none, and keep one that a draft has.

**Patterns the list missed** (by reading): a benefit clause after every procedure step ("This targeted search steers the optimizer toward more favorable basins" [W_TRACK:249]), which is kept only where a reader needs it to repeat the step; "allows for" plus a noun (six times in W_TRACK); an intensifier where a number is available ("remains strong" [W_NONHELICAL:279] for efficiencies of 0.48 to 0.63); section openers and closers that praise ("has achieved remarkable success" [A_SCOUT:242]); the same moral four times (W_MUONISO); a Unicode dash or typographic apostrophe in the LaTeX source (W_TRACK four times, W_HNL and A_SCOUT once; none before 2024), which a polish reports and changes only when asked; an abstract of equal-length sentences (W_QUIRK: 26, 26, 26, 23); and sentence lengths alternated more than chance.

**Marks of an unpolished human hand** (typos, a drifting term, a dropped article) are noted in at least 11 of 17 sources. They show that these texts were not smoothed. They are not to be imitated.

## 5. The protocol register

Over-careful writing repeats every qualifier, defines everything in advance and reads as a log or a rule book. The corpus meets the same needs in five other ways.

- **A qualifier is stated once and then replaced by a handle.** "Model 1" (18 times in W_HNL) and "our benchmark scenario" [W_QUIRK:300] stand for parameter values given once. W_MONOW never repeats the confidence level or the luminosity in its Discussion; the captions carry them. Where the corpus repeats in full, it was judged a weakness or it follows a collaboration convention (the flux condition on seven lines of W_HNL; "corresponding to an integrated luminosity of" three times in A_ETA). A handle may stand for a condition only at a later mention, after the handle was defined in the same section, and never in a headline statement: the first statement of a result, the abstract and the conclusions carry the condition in full. A caveat limits a claim and is never replaced by a handle.
- **Terms are defined in passing,** by apposition, a parenthesis or a "where" clause, at first use (17 of 17); only W_UNCERT has a notation subsection (69 words). Defining formulas (defined as, denote, referred to as, we call) run at 0.40 / 1.54 in W and 0.69 / 2.65 in F.
- **A procedure is narrated with its purpose** ("To suppress top quark backgrounds, events are vetoed if" [A_IDM:95]), and "must" belongs to a cut. Universal words (each, every, always, never) run at 2.96 / 7.22 in W and 2.65 / 4.92 in F, negations at 5.30 / 7.37 and 1.77 / 5.88, "the same / identical" at 0.85 / 3.54 and 0.39 / 0.83. A draft in which most sentences carry "each", "every", "must" or "never" is written as a rule book.
- **A caveat is stated once, where it arises,** usually with what still holds: "This is a highly idealized scenario, but gives a rough upper bound on the performance of the pipeline" [W_QUIRK:288].
- **What was done is said plainly, once.** "Minimal hyper-parameter tuning was performed beyond tuning $\lambda$." [W_UNCERT:249]; "We generate 1M tracks and perform an 80/10/10 train/val/test split." [W_TRACK:203]. A choice made to avoid bias is given as a physical or statistical reason, in one clause: "As the data accommodate both $\alpha=1$ and $\alpha=1.96$, we adopt the larger value to be conservative but consider the full range." [W_CHARM:530].

**Statements about how the analysis was run.** No corpus paper narrates when a choice was frozen or who recorded what, none mentions a random seed, and "in advance" occurs six times, always about the method or the physics. That is silence, not a rule against such statements. A statement that bears on the validity of a result (a test set used once, comparisons fixed before the test data were seen, a departure from that plan) is part of the physics and stays, as `SKILL.md`, "What never changes", sets out. What makes such text read as a protocol is its register, and the register is what a polish changes: the same fact of freezing repeated at every result, a rule given a sentence of its own before each outcome, "we recorded" and "as written", lists of thresholds that outnumber the results. The repair states the fact once, where it applies, as what was done and why, and lets the outcome come before the criterion it met, except where the criterion is relative and the draft does not state the outcome it depends on (`results-and-figures.md`, section 5). A note on the order of operations ("X was done after Y") stays attached to the result it qualifies; split off as a sentence of its own it reads as a log entry and loses its point.

## 6. Subject, verb and plain words

**The thing or the claim comes first.** A sentence starts with what it is about (the detector, the method, the sample, the case in hand) and reaches its verb early, because a reader holds the subject in memory until the verb arrives. "The jet \pt requirement removes low-momentum jets produced in pileup interactions." [A_IDM:95] is a thing with an active verb. A needed phrase in front (a case, a purpose, a condition) may stand there if it is short. The earlier study of five W papers found the first finite verb at a median of word 5; the sign of trouble in section 2 is a verb after word 15.

**Plain verbs.** Use, show, find, estimate, measure, determine, compare, provide, allow, consist of. In the running text of the seventeen papers (x), forms of "use" occur 560 times and forms of "show" 266 times, against 13 of "utilize" (10 in A_SCOUT), 9 of "leverage" (6 in A_SCOUT) and 4 of "facilitate". "It was found that" occurs in none. The action belongs in the verb and not in a noun: W_CHARM writes "requires application of the tagging efficiency to the jets" [W_CHARM:115] where "we apply" would do. "Allow(s) for" is a real tic of the corpus (50 uses in 14 papers, early ones included; x). It is human, and "allows" is still shorter.

**Sober verdicts.** A result is judged by whether it is enough or by a comparison, with the ground beside the word: "This has acceptable timing resolution while providing sufficient light yield for the low beam energies in the experiment, at a reasonable cost." [A_SAC:236]. A_SAC closes results with "meet(s)" seven times. Praise that cannot be checked is rare: "outperform" and "state-of-the-art" occur four times each, in five W papers, and never in F; "excellent" occurs 16 times, ten of them in A_SCOUT (x). A weak result gets a weak word and its cause ("somewhat less efficient than the much simpler task of background-free tracking" [W_QUIRK:330]). When polishing, a praise word or an intensifier on the authors' own result is part of their claim: propose its removal in the report and leave "significantly" before a measured difference alone. A word of identity ("unchanged", "the same", "identical") says that two values are equal: use it only where the printed values are identical, and otherwise write "nearly unchanged" or give both values.

**One name per thing.** A reader takes a new word for a new object, so the name fixed at first use returns unchanged in text, captions and axis labels. In a polish, do not swap a defined term for a synonym; variants that the draft already has are listed in the report, not unified without a word.

## 7. Person, tense and hedging

**Person.** "We" marks what the authors chose, assumed, studied, ran, found or claim: "From these considerations, we conclude the larger Hamamatsu R13478UV PMT, coupled to \pbfII{} crystals, is the best solution for PADME's requirements." [A_SAC:236]; "We run 100 events per crystal length." [A_SAC:272]. Operations on recorded data and the settings of a tool are passive, with the means after "by" or "using": "The timing resolution was determined by extracting the sigmas of a Gaussian fit to each such distribution." [A_SAC:421]. The reader can then tell a decision that a referee may question from mechanics that anyone would repeat. A passive must not hide who decided; a decision keeps its "we" or carries its reason in the same sentence.

| | W | F-own | F-CMS |
|---|---|---|---|
| we / our / us per 1,000 words | median 12.55, maximum 18.18; four papers far lower (0.5, 0.8, 5.4, 7.0) | A_SAC 11.2, A_PROC 1.5 | letters 2.4, A_SCOUT 0.9 |
| "We" in the abstract | 10 of 12 | 2 of 2 | 0 of 3 |

A passive stands in 25 to 55% of W sentences and 37 to 56% of F sentences (counted on all seventeen sources with the script of the earlier Frankenthal skill). Both extremes read as human, so the rate is no target. The reading faulted a passive that hides a decision and a run of "We" openers (6 of 13 sentences in the conclusions of W_TRIBOSON). Default for a paper by a few authors: "we" for choices, studies and findings, also in the abstract. No level is aimed at, and no "we" is removed or added to reach one.

**Tense** (by reading). Present for what the method does, what a figure shows and what a result is. Simple past for what was done once: a test beam, a training run, a failed attempt ("reduced performance, and were not used" [W_TRACK:276]), a named earlier study. A rule or a criterion fixed before the analysis is told in the past tense too, like every other decision taken before the test data were seen, and not in the timeless present of a rule book. Present perfect for the state of the field and to open the conclusions ("We have characterized" [A_SAC:451]). "Will" for forecasts. A change of tense then signals a change of status. The writers are not strict (A_SAC puts some simulation runs in the present), so do not change a tense that a draft uses consistently.

**Hedging.** May, might and could run at 2.46 / 4.27 in W and 0.79 / 1.48 in F. In 17 of 17 papers the authors' own measured results stand in the indicative; the modals belong to other people's physics, to what was not computed and to the outlook. A reading is hedged by its verb ("suggests", "indicates": 0.37 in W, 0.20 in F), a size by one approximator ("roughly", "about"; in F-own these replace error bars). A limit is a flat sentence: "A rigorous study is out of scope for this initial proof-of-principle." [W_NONHELICAL:99]. When drafting, put one hedge on an uncertain statement and none on a measured value. In a polish a hedge of the draft is part of the claim and stays: a second hedge on one claim is proposed for removal in the report, and a modal on a measured value is a question for the authors.

## 8. Connectives

A connector or stance word (a list of about ninety, from However to Here) opens 11.2% of W sentences (maximum 18.7%) and 9.3% of F sentences (maximum 12.0%; the letters 8%). The chain between sentences is made mostly by other means:

- **a repeated noun** as the next subject ("The" opens 13 to 30% of the sentences of a W paper and 33 to 39% of an F document);
- **"This" + noun,** or a short "This is due to";
- **a fronted phrase** naming the case (In, For, At, When, If, With: 8.8 per 1,000 words in W, 4.5 in F): "In the 3-body case," [W_MONOW:381];
- **the cause inside the sentence:** "which" 6.35 (W) and 3.33 (F); "due to" about 1.0; "because" 0.40 and 0.78; ", so" and "and so" 0.41 in W and nearly absent in F except A_SAC; "therefore" 0.5 in both;
- **the paragraph that opens on what the last one left.**

The words differ by writer, and these differences are descriptions, not lists to apply.

| | W | F-own | F-CMS |
|---|---|---|---|
| Turn | "However," as opener (54 of 73 turn openers) | inside the sentence with "but"; "Nevertheless," after an admitted weakness (5 in A_SAC, 3 in the other sixteen papers) | "but" inside the sentence |
| Addition | a new subject; "In addition"; "Additionally," only from 2023 on | "Furthermore,", "Moreover," (early) | few openers |
| Cause | "which", "due to", ", so" | "due to", "since", "thus", "hence" | "because of" |
| Purpose | "To" + verb | "To" + verb; "in order to" (8 of the 23 uses in the corpus are in A_SAC) | "To" + verb |

Mechanical connection is the same adverb at each joint; the nearest corpus case is "Additionally," six times in W_HNL, a late paper. Default: link by content and keep the draft's connectors. Add one only where the two sentences already state the turn in so many words, and add a concessive one only by the test for "Nevertheless," in `profiles.md` (Frankenthal's lexicon), because a connector of concession asserts a relation that the authors may not have stated. Build no additive chain. *What changed from the earlier skills:* one flagged every "Moreover" and "Thus" and cut "in order to"; the other set a share of sentences that should open with a connector and named the ones to add. The seventeen papers support neither a ban nor a share.

## 9. The voice pass

The pass works on one paragraph at a time, after the architecture and results passes, because a sentence in a paragraph that must move is not worth polishing. What it may change, and how far, follows the depth of the polish (`SKILL.md`, "How far a polish goes").

1. **Say what the paragraph is for** in one line. If you cannot, the trouble is not voice; go back to `architecture.md`.
2. **Restate it.** Put the paragraph for yourself into two or three plain sentences, as you would explain it to a colleague. A phrase of the draft with no counterpart in that restatement is a candidate to cut. A reason or an estimate that your restatement needed and the draft lacks is a question for the authors and is not added.
3. **Ask of each sentence whether it adds a fact, a reason or a verdict.** Merge into its neighbour a sentence that only announces, restates or evaluates, or in a full polish cut it, and list it in the report with the reason. A hand-off at the end of a section, a plan sentence at the head of a section with three or more parts, a verdict, and a sentence that says what the result implies for the experiment or the next step are not such sentences and stay. A closing moral that draws a general lesson ("This highlights the importance of ...") is one.
4. **Attach reasons.** Every choice has its reason in the same or the next sentence, and every surprising number its mechanism, in the authors' own words and at the strength they gave it: "We attribute this to" does not become "because".
5. **Let length follow load.** A verdict, a hinge or a bare fact may be short; a claim with its reason is one sentence. In the corpus such a sentence usually falls in the middle half of the length distribution, 16 to 30 words, or a little above it (judgement; the three long sentences quoted in section 1 have 28 to 31 words); this describes the corpus and is no target. Do not split a reason from its claim or vary lengths for their own sake. Then look at what the checker lists: runs of three or more sentences of 14 words or fewer (section E(b)) outside an inventory, and sentences of 45 words or more (section E(f)) that are neither a list nor a definition, deserve a second look.
6. **Run the audit of section 4.** Write none of the patterns that are not used, and recast a sentence that has one so that its content stays. Of the rare ones, keep what the draft has where it carries content. For what the corpus uses differently, apply the content test: two real options, a physical consequence, a noun that the last sentence built.
7. **Check the register of section 5.** Let a handle replace a qualifier only where section 5 allows it; state a caveat once; turn a rule into the step, with its reason where the draft gives one. Keep a statement about how the analysis was run once, where it applies, and take out the voice of a log around it.
8. **Calibrate.** Keep a judgement word that has its ground beside it, and every hedge of the draft. Words of identity only for identical values.
9. **Reread each changed sentence on its own.** Find its main verb: if it comes late, after a pile of nouns, recast the sentence. Count its jobs: if it has two, split it or move one. Reread every pronoun and every "this" or "these" plus a noun whose antecedent may have moved.
10. **Stop, and compare with the inventory** of numbers, units, citations, hedges and caveats made before the pass (`python3 -I -B scripts/paper_check.py --diff OLD.tex NEW.tex`, run from this skill's folder). The voice pass changes no number, unit, citation, hedge or caveat. Stop when each sentence adds a fact, a reason or a verdict and reads without a stumble; a sentence that already does so is left alone, whatever the statistics say, and what counts as done at the depth that the user asked for is set in `SKILL.md`, "How far a polish goes".

**Never, in the name of sounding human:**

- a casual or chatty register, contractions, direct address or exclamation marks (none in 105,000 words);
- jokes, or wit that is not also a statement of physics;
- invented doubt, a hedge on a measured value, or an invented estimate, reason or admission;
- an added "Of course", question or aside that answers no real objection;
- a dropped condition or unit, or a number changed or moved other than as `SKILL.md`, "What never changes", allows;
- a break with the journal's style or the collaboration's conventions;
- planted errors or drifting terms (the slips in the corpus are evidence only);
- sentences cut or joined to move a statistic. The statistics of this file detect a problem; they do not define the cure.
