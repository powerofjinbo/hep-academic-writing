# The corpus and the measurements

Read this file when you need to know what a tag stands for, which file a [TAG:line] citation points to, how a number in this skill was measured, how far a count can be trusted, or the value of a measure for one paper. It holds the corpus table, the eras and why they matter, the counting rules, the main measured tables, the known errors of the counts, and the slips found in the corpus that are not to be imitated.

**Every range in this skill describes these seventeen papers. None is a quota,** and no sentence of a draft is changed in order to move a statistic. The tables are here so that a claim about practice can be checked. They are not here to be matched.

## 1. The seventeen papers

W = the Whiteson group (UC Irvine), twelve papers. F = five documents whose writing Andre Frankenthal led. Year is the year of the first arXiv version. Words are running text (abstract, body and appendices; captions apart) as the checker counts them.

| Tag | arXiv | Title | Year | Genre and venue | Authors | Role of the named writer | Lead confidence | Words | Main source file |
|---|---|---|---|---|---|---|---|---|---|
| W_UNCERT | 2105.08742 | Uncertainty-aware machine learning for high energy physics | 2021 | ML method; Phys. Rev. D 104 (2021) 056026 | 3 | Whiteson last | group | 5,040 | `main.tex` |
| W_TRIBOSON | 2112.00137 | New physics in triboson event topologies | 2021 | search proposal with an EFT interpretation; Phys. Rev. D 105 (2022) 075027 | 5 | Whiteson last | group | 6,734 | `main.tex` |
| W_TOP | 2311.00121 | New physics in single resonant top quarks | 2023 | search proposal; JHEP 02 (2024) 057 | 5 | Whiteson last | group | 2,374 | `main.tex` |
| W_MONOW | 2311.13578 | Hadronic mono-W′ probes of dark matter at colliders | 2023 | search proposal; JHEP 06 (2024) 208 | 8 | Whiteson last | group | 2,446 | `main.tex` |
| W_MUONISO | 2306.15737 | Learning to isolate muons in data | 2023 | ML method on collision data; Phys. Rev. D 108 (2023) 092008 | 3 | Whiteson last | group | 4,206 | `main.tex` |
| W_QUIRK | 2410.00269 | Learning to reconstruct quirky tracks | 2024 | ML method (track finding) with a sensitivity estimate; Phys. Rev. D 114 (2026) 015005 | 7 | Whiteson last | group | 5,949 | `main.tex` |
| W_CALOSIM | 2411.05996 | Fast multi-geometry calorimeter simulation with conditional self-attention variational autoencoders | 2024 | ML method (generative model) | 5 | Whiteson last | group | 2,494 | `main.tex` |
| W_TRACK | 2505.02937 | Fast and Precise Track Fitting with Machine Learning | 2025 | ML method (track fitting) | 8 | Whiteson last | group | 4,858 | `main.tex` |
| W_HNL | 2510.16107 | Characterizing heavy neutral leptons: Measuring parameters, discriminating Majorana versus Dirac, and using FASER2 as a trigger for ATLAS | 2025 | measurement-prospects study; Phys. Rev. D 113 (2026) 035006 | 4 | Whiteson last | group | 5,831 | `characterizingHNLs.tex` |
| W_NONHELICAL | 2509.08878 | Finding unexpected nonhelical tracks | 2025 | ML method (track finding); Phys. Rev. D 113 (2026) 092020 | 2 | Whiteson last | group | 3,745 | `weird_track_finding/main.tex` |
| W_TIME | 2605.11071 | Time-dependent signals of new physics at the LHC | 2026 | search proposal | 6 | Whiteson last | group | 6,255 | `main.tex` |
| W_CHARM | 2609.32054 | The era of charmed resonance searches at the LHC | 2026 | search proposal, a recast of published data | 1 | Whiteson sole author | group | 5,078 | `main.tex` |
| A_SAC | 1809.10840 | Characterization and Performance of PADME's Cherenkov-Based Small-Angle Calorimeter | 2018 | detector paper; Nucl. Instrum. Meth. A 919 (2019) 89 | 25 | Frankenthal first and corresponding author | high | 5,085 | `SAC_paper.tex` |
| A_PROC | 1910.00764 | Searching for Dark Photons with PADME | 2019 | conference proceedings (DPF 2019) | 1 | Frankenthal sole author | high | 1,348 | `DPF2019_AndreFrankenthal.tex` |
| A_IDM | 2305.11649 | Search for inelastic dark matter in events with two displaced muons and missing transverse momentum in proton-proton collisions at √s = 13 TeV | 2023 | CMS letter without headings; Phys. Rev. Lett. 132 (2024) 041802 | CMS Collaboration | he led the analysis and the writing | high | 3,402 | `EXO-20-010_temp.tex` |
| A_ETA | 2305.04904 | Observation of the rare decay of the η meson to four muons | 2023 | CMS letter without headings; Phys. Rev. Lett. 131 (2023) 091903 | CMS Collaboration | he led the writing | high | 2,882 | `BPH-22-003_temp.tex` |
| A_SCOUT | 2403.16134 | Enriching the physics program of the CMS experiment via data scouting and data parking | 2024 | CMS review with many contributing writers; Phys. Rept. 1115 (2025) 2344 | CMS Collaboration | he led the writing | high | 37,220 | `EXO-23-007_temp.tex` |

The corpus has about 105,000 words of running text in 1,033 paragraphs, and 276 captions: 55,010 words in W and 49,937 in F, of which A_SCOUT alone holds 37,220.

**Lead confidence** says how sure it is that the named writer led the writing. It is "high" for all five F documents because he selected them himself as documents whose writing he led. Public records confirm it for A_PROC (sole author and submitter) and A_SAC (first and corresponding author, submitter); for the three CMS papers the records name only the collaboration, so the confidence rests on his own selection. No document of medium confidence exists: a search of INSPIRE and arXiv found no further paper that he led. His PhD thesis (Cornell, 2020), which the earlier skill andre-paper-writing measured, is not on arXiv and is not in this corpus. For the W papers the question is put to the group and not to one person: Whiteson is the last author of eleven and the only author of W_CHARM, the first authors differ from paper to paper, and who drafted which paragraph is not known. The entry "group" means that the paper is evidence for how this group's papers read.

**Genres.** Six ML-method papers (W_UNCERT, W_MUONISO, W_QUIRK, W_CALOSIM, W_TRACK, W_NONHELICAL), six search or phenomenology proposals (W_TRIBOSON, W_TOP, W_MONOW, W_HNL, W_TIME, W_CHARM), one detector paper, one proceedings contribution, two collaboration letters and one collaboration review.

**Sources and citations.** A quote is verbatim LaTeX from the source that arXiv serves for the paper (the latest version in December 2026), with white space collapsed and "[...]" for a cut. [TAG:n] is line n of the main source file named in the table; [TAG:n-m] is a range of lines. In most of these sources one line is one paragraph. Commented-out lines are not part of a paper and are quoted only for one marginal note, where the note is itself the evidence (W_CALOSIM, line 407, a comment macro with the senior author's initials). The sources are not part of this skill; the quotes are short excerpts used to describe style. The W_UNCERT source carries a title that differs slightly from the arXiv title, W_NONHELICAL keeps many commented-out earlier paragraphs, and W_QUIRK and W_MONOW wrap revised passages in a macro that only prints its argument; a quote that crosses such a wrapper keeps it.

## 2. The eras, and why they matter

| Era | Papers | Words | What it can certify |
|---|---|---|---|
| Early, before 2023 | A_SAC (2018), A_PROC (2019), W_UNCERT, W_TRIBOSON (2021) | 18,207 | written before a language model could have helped: a habit found here is human practice |
| Letters, 2023 | A_IDM, A_ETA | 6,284 | passed collaboration review and house style: a habit found here is accepted practice of a large collaboration |
| Middle, 2023 to 2024 | W_TOP, W_MONOW, W_MUONISO, W_QUIRK, W_CALOSIM, A_SCOUT | 54,689 | cannot certify; two thirds of the words are A_SCOUT |
| Late, 2025 to 2026 | W_TRACK, W_HNL, W_NONHELICAL, W_TIME, W_CHARM | 25,767 | cannot certify; may have had help from a language model |

This skill aims at text that reads as a physicist wrote it. The corpus can say what that means only where machine help is excluded, so a pattern is called established human practice only if the early papers or the letters show it. A habit that appears only or mainly from 2023 on is marked wherever the skill mentions it. Three such habits concern architecture (a section that ends on a promise or a moral, conclusions that open by restating the problem, appendices as long as the main text), and several concern wording (`voice.md`). A paragraph that ends on a restatement or a moral is rare in the early papers (4 of about 205) and three to four times as frequent from 2023 on, the letters included (3 of 34).

Two cautions. The eras differ in authors and in genre as well as in date, so a difference between them does not show that any paper was written with a language model; it limits what the corpus can certify. And the early era is small: four papers, two of them by one writer.

## 3. How the numbers were measured

Five kinds of count stand behind the skill. Each statement of practice says, or its file says at the top, which kind it is.

1. **The checker's counting code** (sections A to D of the report of `scripts/paper_check.py`; the measuring code is version 1.1), run on the seventeen arXiv sources. It gives the words, the quoted values per paragraph and per caption, the sentence lengths, the monotony index and fourteen pattern rates. All tables of section 4 below come from one run of it, unless a table says otherwise, and every share and rate is rounded once from the counts. Running the checker on a source reproduces the row of that paper (the checker prints two decimals, so a value such as 19.35 for W_TOP, 44 values in 2,274 words, appears here as 19.3).
2. **Counts by reading.** Sixteen papers were read in full once, and A_SCOUT in its abstract, four of its seven sections and the edges of the others (59% of its words). Their sections, paragraph roles, floats and result numbers were listed by hand. From these lists come the role maps, the classes of first and last sentences of the 74 body sections, the numbers that each of 142 floats gives to the prose, the count of a paper's own result numbers, results in captions, paragraph-final morals, and every judgement of the form "judged a weakness on reading". One reader per paper; the classes are judgement at the edges.
3. **Pattern searches** with regular expressions on the cleaned sentences or on the sources with comments removed: single words and phrases ("Of course", "in principle", "rather than", "which", "because"), classes of paragraph openers, locators. They are surface counts, good to a few per cent for frequent items and to one or two occurrences for rare ones.
4. **A shuffle test** for rhythm: the sentences of each paper were shuffled 300 times inside fixed paragraph sizes and the monotony index was recomputed, to see whether real neighbours are more or less alike than chance.
5. **The scripts of the two earlier skills.** The script of hep-paper-writing measured five W papers (985 prose sentences); the script of andre-paper-writing measured six documents, the thesis among them, and was also run on all seventeen sources for the passive voice and the share of sentences with "we". Their counting rules differ from the checker's (for example in what counts as a word inside a formula), so their figures agree with it to about one word in a median and a few percentage points in a share.

### Counting rules of the checker

- **Running text** is the abstract, the body and the appendices. Comments, the preamble, the title block, floats, tables, displayed equations, the bibliography and the acknowledgments are removed; captions and footnotes are measured apart. `\input` and `\include` are followed and macros defined in the source are expanded.
- **A word** is a token between spaces that holds a letter or a digit. An inline formula counts as one word, a reference to a float or an equation as one word, a citation as none.
- **A sentence** ends at a full stop, question mark or exclamation mark followed by a capital, a digit, a formula or an opening quote, with the usual abbreviations protected (Fig., Eq., et al., e.g., i.e.).
- **A paragraph** ends at a blank line, a heading, a list item or the edge of an environment.
- **A quoted value** is a numeral that reports a quantity, in one of four classes: a value with an uncertainty; a percentage; a number with a unit, a decimal number, a power of ten or "a factor of N"; another numeral (an integer above 12, or any integer after a relation sign). Not counted: integers from 0 to 12 without a unit, number words, years, the numbers of figures, tables, sections and equations, version numbers and names such as "Geant4", and everything inside tables and displayed formulas.
- **The monotony index** is the share of pairs of neighbouring sentences inside one paragraph whose lengths differ by at most three words.
- **The patterns** are word and punctuation patterns without parsing; `scripts/README.md` lists exactly what each one matches.

## 4. The measured tables

### 4.1 Quoted values, by paper

Checker, version 1.1. "Main" is the main text without abstract and appendices. The four shares are percentages of all paragraphs with none, one or two, three to five, and six or more quoted values.

| Tag | Year | Words | Values per 1,000 words (main) | 0 | 1-2 | 3-5 | 6+ | Most in one paragraph | Values per caption | Captions with a value, % |
|---|---|---|---|---|---|---|---|---|---|---|
| W_UNCERT | 2021 | 5,040 | 12.1 | 65 | 20 | 10 | 5 | 9 | 0.93 | 43 |
| W_TRIBOSON | 2021 | 6,734 | 13.7 | 70 | 17 | 6 | 7 | 15 | 0.75 | 45 |
| W_TOP | 2023 | 2,374 | 19.3 | 37 | 37 | 27 | 0 | 5 | 2.50 | 83 |
| W_MONOW | 2023 | 2,446 | 18.0 | 59 | 24 | 12 | 6 | 14 | 1.56 | 67 |
| W_MUONISO | 2023 | 4,206 | 12.9 | 59 | 13 | 19 | 9 | 8 | 0.54 | 31 |
| W_QUIRK | 2024 | 5,949 | 19.0 | 53 | 18 | 14 | 16 | 18 | 1.83 | 83 |
| W_CALOSIM | 2024 | 2,494 | 22.6 | 62 | 14 | 14 | 10 | 13 | 2.70 | 70 |
| W_TRACK | 2025 | 4,858 | 7.3 | 72 | 19 | 9 | 0 | 5 | 0.12 | 8 |
| W_HNL | 2025 | 5,831 | 23.6 | 39 | 25 | 19 | 18 | 13 | 4.15 | 85 |
| W_NONHELICAL | 2025 | 3,745 | 9.7 | 73 | 17 | 10 | 0 | 4 | 0.27 | 20 |
| W_TIME | 2026 | 6,255 | 15.8 | 45 | 26 | 19 | 9 | 12 | 1.71 | 29 |
| W_CHARM | 2026 | 5,078 | 21.9 | 46 | 32 | 17 | 5 | 11 | 0.62 | 44 |
| A_SAC | 2018 | 5,085 | 27.5 | 35 | 27 | 23 | 15 | 11 | 1.45 | 75 |
| A_PROC | 2019 | 1,348 | 19.6 | 50 | 25 | 19 | 6 | 9 | 0.71 | 43 |
| A_IDM | 2023 | 3,402 | 22.2 | 22 | 28 | 22 | 28 | 16 | 2.00 | 50 |
| A_ETA | 2023 | 2,882 | 31.1 | 0 | 6 | 50 | 44 | 11 | 0.71 | 43 |
| A_SCOUT | 2024 | 37,220 | 17.5 | 45 | 22 | 21 | 12 | 13 | 0.97 | 45 |

Medians of the main-text density: W 16.9 (7.3 to 23.6), F 22.2 (17.5 to 31.1), early papers 16.7, late papers 15.8. There is no shift with date. Nearly all caption values are conditions (luminosity, confidence level, benchmark masses, a working point).

### 4.2 Quoted values per 1,000 words, by type of section

The type of each paragraph (abstract, introduction, method, results, conclusions) was assigned by hand from the role maps of the reading; the counts are those of table 4.1. Rates are rounded to whole numbers once, from the counts, in the rows and in the ranges alike.

| Tag | Year | Main | Abstract | Introduction | Method | Results | Conclusions |
|---|---|---|---|---|---|---|---|
| W_UNCERT | 2021 | 12.1 | 0 | 0 | 18 | 13* | 2 |
| W_TRIBOSON | 2021 | 13.7 | 40 | 13 | 7 | 34 | 10 |
| W_TOP | 2023 | 19.3 | 40 | 0 | 30 | 7 | 40 |
| W_MONOW | 2023 | 18.0 | 44 | 3 | 28 | 21 | 17 |
| W_MUONISO | 2023 | 12.9 | 0 | 5 | 12 | 39 | 0 |
| W_QUIRK | 2024 | 19.0 | 0 | 2 | 20 | 27 | 5 |
| W_CALOSIM | 2024 | 22.6 | 7 | 0 | 38 | 45* | 0 |
| W_TRACK | 2025 | 7.3 | 4 | 2 | 15 | 9 | 2 |
| W_HNL | 2025 | 23.6 | 39 | 18 | 27 | 35 | 27 |
| W_NONHELICAL | 2025 | 9.7 | 0 | 0 | 9 | 17 | 0 |
| W_TIME | 2026 | 15.8 | 0 | 7 | 24 | 22 | 3 |
| W_CHARM | 2026 | 21.9 | 11 | 0 | 25 | 34 | 18 |
| A_SAC | 2018 | 27.5 | 57 | 14 | 34 | 16 | 29 |
| A_PROC | 2019 | 19.6 | 14 | 0 | 24 | 4 | none |
| A_IDM | 2023 | 22.2 | 18 | 8 | 26 | 39 | 14 |
| A_ETA | 2023 | 31.1 | 35 | 16 | 31 | 38 | 35 |
| A_SCOUT | 2024 | 17.5 | 0 | 10 | 17 | 22 | 5 |
| W, median (range) | | 16.9 (7.3 to 23.6) | 6 (0 to 44) | 2 (0 to 18) | 22 (7 to 38) | 25 (7 to 45) | 4 (0 to 40) |
| F, median (range) | | 22.2 (17.5 to 31.1) | 18 (0 to 57) | 10 (0 to 16) | 26 (17 to 34) | 22 (4 to 39) | 21 (5 to 35) |

\* Tool and hand count disagree strongly here; trust neither. In W_CALOSIM the tool counts the geometry labels "(48,48)" as values; by hand the results section has two values, or 6.5 per 1,000 words. In W_UNCERT the tool misses symbolic conditions such as z = π/4; by hand the results text has about 39 per 1,000 words, all of them condition labels.

What the table shows: method text is as dense in numbers as results text in both groups, and most quoted values are settings, thresholds and conditions (36 of 50 in W_TOP, 55 of 78 in A_IDM, 40 of 78 in A_ETA, by hand).

### 4.3 Results paragraphs by number of quoted values

The 239 paragraphs that the reading classed as results. Shares in percent; n is the number of results paragraphs.

| Tag | n | 0 | 1-2 | 3-5 | 6+ | Most in one paragraph |
|---|---|---|---|---|---|---|
| W_UNCERT | 5 | 40 | 40 | 20 | 0 | 3 |
| W_TRIBOSON | 11 | 27 | 27 | 9 | 36 | 15 |
| W_TOP | 3 | 33 | 67 | 0 | 0 | 1 |
| W_MONOW | 6 | 33 | 50 | 0 | 17 | 8 |
| W_MUONISO | 4 | 25 | 0 | 25 | 50 | 8 |
| W_QUIRK | 22 | 41 | 27 | 14 | 18 | 18 |
| W_CALOSIM | 4 | 25 | 0 | 50 | 25 | 7 |
| W_TRACK | 15 | 73 | 13 | 13 | 0 | 4 |
| W_HNL | 7 | 14 | 29 | 29 | 29 | 10 |
| W_NONHELICAL | 19 | 58 | 21 | 21 | 0 | 4 |
| W_TIME | 21 | 29 | 33 | 24 | 14 | 10 |
| W_CHARM | 4 | 25 | 50 | 0 | 25 | 8 |
| A_SAC | 12 | 50 | 25 | 25 | 0 | 5 |
| A_PROC | 3 | 67 | 33 | 0 | 0 | 1 |
| A_IDM | 2 | 0 | 0 | 50 | 50 | 10 |
| A_ETA | 5 | 0 | 20 | 20 | 60 | 11 |
| A_SCOUT | 96 | 33 | 22 | 30 | 15 | 11 |
| W, pooled | 121 | 40 | 27 | 17 | 15 | |
| F, pooled | 118 | 34 | 22 | 29 | 15 | |
| Early papers, pooled | 31 | 42 | 29 | 16 | 13 | |
| Late papers, pooled | 66 | 45 | 26 | 20 | 9 | |

Over the 239 results paragraphs the number of quoted values has median 2, 90th percentile 7, 95th percentile 8 and maximum 18; per 100 words (paragraphs of 40 words or more) the median is 1.6 and the 90th percentile 5.3. Three in five carry at most two values: 148 of 239, of which 82 of the 121 in W and 66 of the 118 in F. A results paragraph with six or more values is in the top 15% (36 of 239). In most of those 36 the values are scan coordinates and conditions, and about a dozen enumerate results case by case. A paragraph of any type with two or more values that carry an uncertainty is rarer still: 8 of about 1,030. These figures say which paragraphs of a draft to reread. They set no limit.

### 4.4 Rhythm, by paper

Checker, version 1.1. Shares are percentages of sentences.

| Tag | Sentences | Median, words | 12 or fewer | 30 or more | 40 or more | Monotony index | Sentences per paragraph (median) | One-sentence paragraphs, % |
|---|---|---|---|---|---|---|---|---|
| W_UNCERT | 227 | 21 | 10.1 | 19.8 | 4.0 | 21.6 | 3 | 8.6 |
| W_TRIBOSON | 286 | 21 | 12.6 | 28.7 | 7.0 | 22.1 | 4 | 14.7 |
| W_TOP | 107 | 21 | 13.1 | 20.6 | 5.6 | 23.4 | 3 | 6.9 |
| W_MONOW | 109 | 22 | 16.5 | 22.0 | 5.5 | 17.3 | 3 | 10.0 |
| W_MUONISO | 178 | 22 | 12.9 | 25.3 | 7.3 | 22.6 | 5 | 0.0 |
| W_QUIRK | 237 | 24 | 7.2 | 30.0 | 8.9 | 25.3 | 4 | 2.0 |
| W_CALOSIM | 113 | 21 | 12.4 | 20.4 | 4.4 | 22.6 | 4 | 7.1 |
| W_TRACK | 208 | 22 | 11.5 | 22.1 | 6.7 | 21.9 | 3 | 9.6 |
| W_HNL | 217 | 25 | 11.1 | 34.6 | 16.6 | 18.1 | 3 | 3.6 |
| W_NONHELICAL | 166 | 21 | 16.3 | 24.7 | 4.2 | 22.8 | 3 | 11.8 |
| W_TIME | 246 | 24 | 8.5 | 30.9 | 8.5 | 21.8 | 4 | 1.9 |
| W_CHARM | 206 | 22 | 14.6 | 29.1 | 11.7 | 19.5 | 2 | 22.5 |
| A_SAC | 233 | 20 | 15.9 | 18.5 | 4.7 | 26.9 | 3 | 6.6 |
| A_PROC | 67 | 19 | 19.4 | 11.9 | 3.0 | 31.4 | 4 | 6.7 |
| A_IDM | 135 | 23 | 9.6 | 29.6 | 11.1 | 20.5 | 8 | 0.0 |
| A_ETA | 122 | 22 | 9.0 | 23.0 | 8.2 | 23.1 | 6 | 0.0 |
| A_SCOUT | 1,485 | 24 | 8.8 | 28.7 | 9.1 | 22.7 | 4 | 4.1 |

Pooled over each group the distribution of sentence length is nearly the same: 10th percentile 12 words (W) and 13 (F), quartiles 16, 22 and 30 (W) and 17, 23 and 30 (F), 90th percentile 38 in both. The eras differ mostly in the upper half: the median sentence has 21 words in the early papers and 23 in the late ones, the 90th percentile 35 and 39, and sentences of 50 words or more are 0.7% of the early papers and 4.1% of the late ones. Two of the four early papers are Frankenthal's own-voice documents, which have the shortest sentences of the corpus, so genre explains part of the difference. In the shuffle test the real monotony index is at or above the shuffled one in 14 of 17 papers (difference from 2.0 points below to 5.6 above, median 1.7 above), and no paper lies more than one standard deviation below it.

### 4.5 Patterns per 1,000 words

Checker, version 1.1. The columns are, in order: contrast frames ("rather than", "instead of", "not X but Y", "not only ... but", ", not"); dashes used as punctuation; a colon followed by a clause; signposts at the start of a sentence (Furthermore, Moreover, Additionally, In particular, Specifically, Notably, Here, and similar); the praise and emphasis list (crucial, key, novel, powerful, robust, significantly outside a statistical sense, leverage, highlight, and similar); participial tails; "This" or "These" at the start of a sentence; "we", "our", "us"; questions; parenthetical asides of two or more words; semicolons; "respectively"; turn openers (However, But, Yet, Still, Of course, Indeed, In practice).

| Tag | Contrast | Dashes | Colon + clause | Signposts | Praise | Part. tail | This/These | we | ? | Asides | ; | resp. | Turns |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W_UNCERT | 0.20 | 0.00 | 0.20 | 0.40 | 0.79 | 0.20 | 3.37 | 5.36 | 0.00 | 0.79 | 1.59 | 1.39 | 0.60 |
| W_TRIBOSON | 0.00 | 0.00 | 0.00 | 0.30 | 1.19 | 0.89 | 3.56 | 16.04 | 0.00 | 0.89 | 2.82 | 0.15 | 0.74 |
| W_TOP | 0.42 | 0.00 | 0.00 | 0.84 | 1.26 | 2.53 | 1.68 | 12.64 | 0.00 | 0.00 | 2.11 | 0.42 | 1.26 |
| W_MONOW | 0.82 | 0.00 | 0.00 | 0.00 | 1.23 | 0.82 | 2.45 | 6.95 | 0.00 | 1.64 | 0.41 | 0.00 | 0.00 |
| W_MUONISO | 1.19 | 0.71 | 0.24 | 1.19 | 0.95 | 0.71 | 5.23 | 13.08 | 0.00 | 1.43 | 1.43 | 0.71 | 0.71 |
| W_QUIRK | 0.84 | 0.00 | 0.17 | 0.34 | 1.68 | 1.85 | 3.87 | 13.11 | 0.00 | 1.85 | 1.34 | 0.17 | 1.51 |
| W_CALOSIM | 0.80 | 0.00 | 0.00 | 0.40 | 2.41 | 0.80 | 5.61 | 0.80 | 0.00 | 0.40 | 1.20 | 0.80 | 2.00 |
| W_TRACK | 1.44 | 0.62 | 1.03 | 1.24 | 3.29 | 1.24 | 5.15 | 11.94 | 0.00 | 1.24 | 0.82 | 0.00 | 1.24 |
| W_HNL | 0.17 | 0.00 | 0.34 | 1.37 | 1.37 | 1.54 | 2.23 | 18.18 | 0.00 | 1.03 | 0.86 | 1.54 | 1.71 |
| W_NONHELICAL | 0.53 | 0.00 | 0.00 | 0.53 | 1.34 | 0.53 | 2.14 | 0.53 | 0.00 | 0.53 | 1.34 | 0.00 | 1.60 |
| W_TIME | 0.32 | 0.64 | 0.32 | 1.44 | 1.92 | 1.92 | 2.24 | 12.47 | 0.00 | 2.88 | 2.56 | 0.16 | 1.76 |
| W_CHARM | 1.77 | 0.00 | 1.38 | 0.00 | 0.98 | 1.18 | 2.17 | 13.59 | 0.39 | 0.20 | 4.73 | 0.00 | 2.36 |
| A_SAC | 0.39 | 0.20 | 0.59 | 0.79 | 1.38 | 1.18 | 3.74 | 11.21 | 0.00 | 5.90 | 0.98 | 0.20 | 0.20 |
| A_PROC | 0.74 | 1.48 | 2.23 | 2.23 | 0.00 | 0.74 | 3.71 | 1.48 | 0.00 | 2.23 | 0.00 | 0.00 | 0.00 |
| A_IDM | 0.00 | 0.00 | 0.29 | 1.47 | 1.18 | 1.18 | 4.12 | 2.35 | 0.00 | 7.35 | 0.59 | 0.88 | 0.29 |
| A_ETA | 0.35 | 0.00 | 0.00 | 1.39 | 1.04 | 4.16 | 4.86 | 2.43 | 0.00 | 2.43 | 1.04 | 1.04 | 0.35 |
| A_SCOUT | 0.21 | 0.08 | 0.43 | 0.91 | 2.26 | 0.97 | 3.28 | 0.89 | 0.00 | 2.71 | 0.62 | 1.02 | 0.27 |
| W, median / maximum | 0.67 / 1.77 | 0 / 0.71 | 0.18 / 1.38 | 0.47 / 1.44 | 1.30 / 3.29 | 1.03 / 2.53 | 2.91 / 5.61 | 12.55 / 18.18 | 0 / 0.39 | 0.96 / 2.88 | 1.39 / 4.73 | 0.17 / 1.54 | 1.39 / 2.36 |
| F, median / maximum | 0.35 / 0.74 | 0.08 / 1.48 | 0.43 / 2.23 | 1.39 / 2.23 | 1.18 / 2.26 | 1.18 / 4.16 | 3.74 / 4.86 | 2.35 / 11.21 | 0 / 0 | 2.71 / 7.35 | 0.62 / 1.04 | 0.88 / 1.04 | 0.27 / 0.35 |
| Early, median / maximum | 0.30 / 0.74 | 0.10 / 1.48 | 0.40 / 2.23 | 0.59 / 2.23 | 0.99 / 1.38 | 0.81 / 1.18 | 3.63 / 3.74 | 8.29 / 16.04 | 0 / 0 | 1.56 / 5.90 | 1.29 / 2.82 | 0.17 / 1.39 | 0.40 / 0.74 |
| Late, median / maximum | 0.53 / 1.77 | 0 / 0.64 | 0.34 / 1.38 | 1.24 / 1.44 | 1.37 / 3.29 | 1.24 / 1.92 | 2.23 / 5.15 | 12.47 / 18.18 | 0 / 0.39 | 1.03 / 2.88 | 1.34 / 4.73 | 0 / 1.54 | 1.71 / 2.36 |

The breakdown behind some of these rates matters more than the rate. Of the contrast frames, "rather than" occurs 24 times in W and once in F, with one use in the early papers; "not X but Y" and "not only ... but" occur in five papers, none of them an early paper or a letter. Among the signposts, "Additionally" opens no sentence in the early papers or the letters. Of the turn openers, 54 of 73 in W are "However". `voice.md` gives the reading of each pattern.

### 4.6 Tables kept in other files

The classes of first and last sentences of the 74 body sections, the classes of paragraph openers, the rate of locators and the word shares of sections by genre are in `architecture.md`. The word-level rates by group (hedges, degree words, connectives, "which", "because") are in `voice.md`. The passive voice and the share of sentences with "we" for each paper, and the tables of the two earlier skills, are in `profiles.md`.

## 5. Known errors of the counts

- **Small documents.** A_PROC has 67 sentences and 7 captions, and each letter about 130 sentences. One sentence is 1.5% of A_PROC, and one caption is 14% of its captions.
- **Unequal weights.** A_SCOUT holds three quarters of the F words and two thirds of the middle era. A pooled F figure is mostly A_SCOUT; the per-paper columns are the safer reading.
- **Quoted values.** Numbers in tables and displayed formulas are not counted, by design. Whether a small integer counts depends on a unit list ("5 GeV" counts, "5 hits" does not). Labels can be read as values (the geometry labels of W_CALOSIM) and symbolic conditions are missed (W_UNCERT). A count between 2005 and 2035 without a unit is read as a year. A hand count of A_SAC agrees with the tool to 7% in total.
- **Sentences.** An inline formula is one word however long it is, so text with much inline mathematics looks shorter than it reads. A sentence that starts with a symbol or a lower-case word is not split from the one before.
- **Patterns.** Participial tails are counted only in the last third of a sentence: the tool finds 6 in W_TRACK against 22 by reading, and 9 against 22 in W_HNL. The contrast count includes concessions and ", not" where no contrast is meant. "Colon followed by a clause" includes some list colons. The praise list counts "key" and "landscape" in a literal sense too. Trust the order of magnitude of a pattern rate and nothing finer. Captions, footnotes and tables are not searched.
- **The passive.** It is a form of "be" followed within three words by a past participle. Reduced passives ("data collected in 2018") are missed, and adjectival participles ("is expected") are counted.
- **Hand counts.** The tally of numbers per float (142 floats) is good to about five. The classes of section openers and closers have borderline cases. Results in captions were counted as 5 of 20 for A_SAC in this reading and as 8 of 20 by the earlier skill, which also counted qualitative findings.
- **A_SCOUT by reading.** The reading covered 59% of that paper, so its hand counts refer to the parts read; its tool counts cover all of it.
- **Thin evidence.** On uncertainties in prose the corpus says little: most of it is projections, toy studies and detector tests, and only the two letters report a measurement with a statistical uncertainty. On model-to-model differences against the spread between random seeds it says nothing, and no paper prints a paired difference with its own uncertainty, so the exception that `SKILL.md` (principle 11) allows for such a difference rests on statistics and not on practice.

## 6. Slips in the corpus that must not be copied

The papers are good and they are not polished to the last line, which is part of why they read as human. The slips below are evidence of that. They are never models, and none is to be planted in a text.

**Architecture.**
- A float that is announced and never read: at least one in 11 of 17 papers. "Distributions of expected background and signals are shown in Fig.~\ref{fig:sbmet}." [W_MONOW:356] is all the text says of that figure; the headline figure of W_TOP gets one such sentence (line 281); the main results table of W_TRACK gets "Means and variances are presented in Tab.~\ref{tab:helical_parameters}." [W_TRACK:287]; A_PROC reads none of its seven figures.
- A float or an appendix that is never cited: in five of the eight W papers with appendices.
- A roadmap that disagrees with the paper: at least four W papers (W_TOP promises results that never come; W_NONHELICAL cites one section twice).
- A term or a result used before it is introduced: sPlots in W_MUONISO (line 114, introduced at line 123); a result bridged with "(described later)" [A_ETA:188]; the binning rule of A_IDM, given after the tests that used it.
- A section that stops on a setting: a quarter of the body sections. A section that ends on a promise: "In practice, the mixture-of-experts approach offers an efficient and effective approximation to the full inversion task." [W_TRACK:280]
- A caveat written out twice: "Note that this procedure can only correct for average energy leakage" [A_SAC:346] and "We emphasize that this procedure can only correct for \emph{average} energy leakage" [A_SAC:406]; one sentence pasted into five captions of W_TRIBOSON.
- Protocol that crowds out results: W_UNCERT gives 468 words to five nearly identical architecture subsections and 126 to the results they serve.
- An overloaded paragraph: one of 362 words in A_IDM holds the model, the gap, the claim, the outlook and a pointer to the data.
- A requirement that is never closed: two of the six requirements of A_SAC get no verdict sentence.
- Conclusions that hold a result number the body never derives: "rates higher than \SI{100}{\mega\hertz}" [A_SAC:451]. Conclusions broken into seven short paragraphs (W_CHARM).

**Numbers.**
- A headline that changes form between abstract, body and conclusions, in six W papers (W_TOP, W_MONOW, W_TRIBOSON, W_QUIRK, W_CALOSIM, and W_TRACK, which keeps its digits but drops "more than" once). W_QUIRK gives "$60-80$\%" [W_QUIRK:350], "in excess of 50\%" [W_QUIRK:547] and "$\sim 40-90\%$" [W_QUIRK:561]. W_CALOSIM gives "over 70\%" [W_CALOSIM:88] in the abstract, "in some cases by two orders of magnitude" [W_CALOSIM:390] in the results and "smaller Wasserstein distances" [W_CALOSIM:402] in the conclusions, and the body never derives the 70%.
- A percentage called a factor: "by a factor of 10\%" [W_HNL:277]; "by a factor of roughly 30\%" [A_SAC:215].
- A number list: a paragraph of 18 values in 137 words (W_QUIRK, line 360); 15 values where no table exists (W_TRIBOSON, line 886); a table recited, 12 of its 14 values (W_MUONISO, lines 154 to 166); "are 618906, 719349 and 818201 respectively." [W_UNCERT:336]
- A claim that cannot be checked: "Efficiencies on the non-helical tracks are given in Table~\ref{tab:sm-sm+sig}, and are quite poor," [W_NONHELICAL:268]; "the uncertainty aware classifier maintains its ideal performance while the baseline classifier becomes less powerful." [W_UNCERT:414], where no width or interval is given in text or caption; "more precise", half of the title of W_TRACK, is never tied to a table entry.
- A caption that rounds what the text gives exactly: "The SAC timing resolution of roughly \SI{80}{\ps} meets PADME's requirements." [A_SAC:425] for a result of 81 ps. A pointer and a caption that name the plotted quantity differently (W_TRACK, line 287 and its table).
- A headline with no uncertainty anywhere (A_SAC). A preview in the introduction without the proviso of its result (W_HNL).

**Voice.**
- A late verb under a pile of nouns: "A measure of the pipeline's ability to recover physically motivated signals is provided by this Section." [W_NONHELICAL:427]; "When comparing the \met+$W'$ channel to the jet+$W'$ channel, considerations on the effect of the trigger have to be made." [W_MONOW:387]
- An inventory chopped into short sentences inside a description: "An electromagnetic calorimeter stops electrons and photons and measures their energies. A hadronic calorimeter measures the energy of charged pions and distinguishes them from muons." [W_HNL:184]
- A tail that comments: ", underscoring the importance of training in data" [W_MUONISO:166]. A closing moral: "This highlights the importance of constraining the background model uncertainty in the signal region." [W_TIME:455] One moral drawn four times in one paper (W_MUONISO).
- A benefit clause after a step of a procedure: "This targeted search steers the optimizer toward more favorable basins" [W_TRACK:249], in a run of four sentences that open with "This" and a noun.
- An intensifier where a number is available: "remains strong" [W_NONHELICAL:279] for efficiencies of 0.48 to 0.63.
- A praise register in the frame of a paper: "has achieved remarkable success" [A_SCOUT:242]; "stand poised to elevate not only the quantity but also the caliber of data" [A_SCOUT:2066].
- One opener at every joint: "Additionally" six times in W_HNL. Six of thirteen sentences that open with "We" in the conclusions of W_TRIBOSON. Two questions in the introduction of W_CHARM. An abstract whose four sentences have 26, 26, 26 and 23 words (W_QUIRK).
- Secondary terms that drift, in at least six W papers; in A_SAC the fit parameters carry one pair of names in the equation and another in the text.
- Plain slips of an unpolished hand, noted in at least 11 of 17 sources: "If carbon electrons and protons annihilate" [A_PROC:66], where positrons are meant; "for two different number of" [A_PROC:173]; "Fig." at the start of a sentence (A_PROC, A_SAC).

**Collaboration and venue conventions,** right in their place and wrong outside it: "A search for dark matter in events with a displaced nonresonant muon pair and missing transverse momentum is presented." [A_IDM:40]; "No significant excess over the predicted backgrounds is observed." [A_IDM:40]; the standard detector paragraph; the summary that opens "In summary,"; paired values in mirrored parentheses; paragraphs of eight sentences in a letter without headings.

## 7. What the corpus cannot support

- Frankenthal's own voice is two documents of about 5,100 and 1,350 words. Habits seen only in his three collaboration papers cannot be told apart from house style.
- The corpus holds papers of one group and of one further writer, all in collider and detector physics. It describes how these physicists write. It is not a sample of the field.
- It holds no paper known to be machine-written, so the audit of language-model patterns compares eras inside the corpus; it does not compare human text with machine text.
- It holds no theory paper, no long experimental paper by a few authors, and no thesis.
- Of the public style guides, the APS guide was read (`journal-style-aps.md`); the ATLAS and LHCb guides could not be obtained, and no public copy of a CMS guide was found.
