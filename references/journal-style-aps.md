# Journal style: what a Physical Review paper requires

Read this file when the target is a Physical Review journal and a point of form must be settled: title, abstract, references to floats, captions, tables, numbers, uncertainties, abbreviations, hyphens, lists, footnotes or end matter. It holds the rules of the American Physical Society (APS) that bear on the text, each with its locator. The APS texts are silent on tense, person, paragraph construction and the narration of results; the other reference files settle those.

**Sources and locators.** SG is the *APS Journals Style Guide for Authors*, in the edition dated November 2026 on its title page; [SG p. N] is its printed page. PRD is the Publishing Guidelines page of Physical Review D, TI the APS memo on titles, SB the APS page "Style Basics" and NT the APS page "General Notation and Terminology"; these web pages have no page numbers. Quotes are verbatim.

**What was not available.** The ATLAS Style Guide and the LHCb writing guidelines could not be obtained when this skill was built, and no public CMS guide was reached. Nothing here is filled in from memory. A collaboration paper follows the rules of its collaboration, so ask the authors for that guide.

**Precedence.** A journal or collaboration rule wins over a habit of the corpus and over personal style. Say in the report where the journal's form replaced a form of the draft. A journal form applied to a number (a numeral written as a word, "E" notation turned into a power of ten) changes how the number is written and never its value (`SKILL.md`, "What never changes"), and each such change is listed in the report.

## 1. Prose

- "Clear, simple sentence structure best presents scientific ideas and mathematical formulas." [SG p. 47]
- The reader is an expert in one of the journal's areas, and the text "should avoid unfamiliar terminology." [PRD]
- "Contractions should not be used" and "American, not British, spellings are used except in proper names." [SG p. 51]
- Lists run inside the paragraph, "with the items identified by (1), (2), etc.", and "Do not use bulleted lists." [SG p. 50] A list of contributions in an introduction is therefore numbered inside its sentence.
- Em dashes "may be used as a substitute for comma or parentheses, except where adjacent to variables or an equation" [SG p. 48]. The corpus rarely uses them, so the permission is no reason to add one.
- "APS journals use the serial (Harvard or Oxford) comma.", and commas stand around "e.g.", "i.e." and "respectively" [SG p. 48]. At the start of a sentence the guide prefers "For example" and "That is" to the Latin abbreviations [SG pp. 74 and 78].
- An equation belongs to its sentence: "Punctuate mathematical expressions as parts of sentences" [SG p. 47].

## 2. Title and abstract

- "Titles should be self-contained, simple, and concise. Nonstandard abbreviations, acronyms, and terminology should be avoided." [SG p. 5] "Avoid titles framed as queries." "Do not use words that praise the quality of the work (precise, important, accurate)" [TI]. Physical Review D titles take sentence case [SG p. 5].
- "Abstracts should concisely summarize the subjects, conclusions, and results of the manuscript." They are one self-contained paragraph without numbered references, displayed equations, tables, coined words or unexplained acronyms [SG p. 10], of "about 5% of article length and < 500 words for all journals except PRL" [SG p. 11].

## 3. Architecture and end matter

- "Each subdivision of a heading indicates a more specific topic." Equations, tables, figures and references "should follow a sequential numerical scheme in order to ensure a logical development of subject matter." [SG p. 11] Floats are therefore cited in number order.
- "Appendixes should not consist of only figures or tables or diagrams without any accompanying explanatory text and citation of these elements." [SG p. 25]
- "The paper must stand on its own; it must be understandable and convincing without the Supplemental Material." [SG p. 46]
- End matter comes in this order: acknowledgments, author contributions, data availability, conflicts of interest, AI use disclosure [SG pp. 20 to 24]. Appendixes follow the acknowledgments and precede the references [SG p. 24]. A data availability statement is required [PRD].
- "Authors must declare any substantive use of AI such as assistance with scientific reasoning or interpretation, drafting or revising scientific claims, conclusions or explanations" [SG p. 24]. When you have drafted or revised claims in a paper for an APS journal, remind the authors of this statement in the report, under the conventions. The guide keeps it out of the acknowledgments [SG p. 19]; Style Basics allows it there [SB].

## 4. Fig., Table, Sec., Eq., Ref.

- "For figure citations, use “Figure” at the beginning of a sentence and “Fig.” elsewhere." Panels are cited as "Fig. 1(a)" [SG p. 17].
- "Tables are numbered with roman numerals (I, II, III, etc.)." "There is no abbreviation for table citations." [SG p. 17]
- "Sec." and "Ref." are written out as the first word of a sentence [SG pp. 85 and 86], and so is "Equation"; "Eq." is recommended before an equation number in text [SG p. 75].
- URLs belong in the reference list and not in the body of the paper [SG p. 15].

## 5. Captions and tables

- "Each figure must have a caption that makes the figure intelligible without reference to the text. Define figure symbols and curves either in a legend in the figure itself or in the caption." Each panel is labelled and described [SG p. 44]. The rule asks for description and definitions. The APS texts that were read nowhere ask for results in a caption, so the default of this skill (no result values in captions) agrees with it.
- "It is best to treat tabular material consisting of more than approximately four lines as a separate numbered table, complete with a descriptive caption that does not include reference to the text." [SG p. 36] This is the journal's own support for moving a list of values out of a paragraph.
- In a table, symbols and abbreviations that pertain to the whole table are defined in the caption, and "Quantities that appear in the headings should be followed by units, given in parentheses." [SG p. 37] A caption carries no footnote; the information goes into the caption itself [SG p. 26].

## 6. Numbers, units and uncertainties

- "Use words for numbers up through ten [...] and numerals for numbers 11 and above" [SG p. 57]. But "Numbers used as nouns are always numerals", as in "factor of 4" and "2 orders of magnitude", and so is a number before a unit [SG p. 57].
- A sentence should not open on a numeral: "recast the sentence so that it begins with a word" [SG p. 57].
- A unit symbol follows a numeral ("1 cm (not 1 centimeter or one cm)") a full space away; the percent sign is closed up; the unit is spelled out after words, as in "a few centimeters" [SG p. 56].
- Uncertainties are labelled, "e.g., 2.62 (syst.) 5.21 (stat.) or 2.62 (syst) 5.21 (stat)" [SG p. 54], or enclosed in parentheses, as in "6532(12)" [NT]. "“E” notation should be changed to power of 10" [NT].

## 7. Abbreviations

- "Abbreviations used more than once should be defined the first time they are introduced in the abstract and in the text" [SG p. 54], so an abbreviation is defined twice.
- "Use one definition of the initialism or acronym throughout the paper." "Avoid excessive use of acronyms" [SG p. 54].
- The guide's list stars what needs no definition [SG p. 68]; rms and QCD are starred [SG pp. 85 and 86]. "MC" is listed without a star [SG p. 80], "ML" as "monolayer" and "NN" as "nearest neighbor" [SG pp. 81 and 82], so a machine-learning paper defines all three.

## 8. Hyphenation

- Prefixes are closed up ("nonradioactive", "multichannel") [SG p. 51], except "when a double letter is produced (e.g., semi-infinite, multi-ion, non-negligible, sub-barrier)" [SG p. 52].
- A compound modifier may take a hyphen before its noun and takes none after it; none follows an adverb in -ly; "Hyphenation should be consistent throughout." [SG p. 53]

## 9. Footnotes; tense and person

- Physical Review D allows "short commentary in footnotes" [PRD], but none on the title [TI].
- On tense, voice and person the APS texts give no rule. The guide's own example sentences use the first person plural: "We obtained 125 values for" [SG p. 57]. Follow `voice.md`, section 7.
