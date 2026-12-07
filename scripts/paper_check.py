#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""paper_check.py - the single checker of the hep-academic-writing skill.

It measures a LaTeX paper and lists passages for a second look.  It judges nothing: every
figure is a count of surface features, every flag asks the writer to reread a passage.

Usage
    python3 -I -B paper_check.py MAIN.tex [MORE.tex ...] [--profile NAME] [--only LETTERS]
                                 [--max-flags N] [--json] [--top N] [--scope all|main] [--dump]
                                 [--known A,B]
    python3 -I -B paper_check.py --diff OLD_MAIN.tex NEW_MAIN.tex [--max-flags N] [--json]

    MAIN.tex      the main file; \\input, \\include, \\subfile and \\import are followed.  Several
                  files are read as one draft, in the order given.
    --profile     which corpus range is printed first in the summary: ml-method (default),
                  proposal, experimental, letter
    --only        print some sections only, e.g. --only SE or --only B,F (S summary, A to H below)
    --max-flags   how many passages to list per kind of flag (default 12, and all with --diff; 0 = all)
    --json        print the same data as JSON instead of the text report
    --top N       how many of the densest paragraphs and captions to list in B (default 10)
    --scope       all (default): abstract, sections and appendices; main: sections only
    --dump        print every sentence as the tool read it, with the values it counted
    --known       acronyms that need no definition in this paper (comma separated)
    --diff        compare two versions of a paper (section G): every value, table cell, citation,
                  label, formula, hedge word and sentence that changed place or form; exit code 0

Sections of the report
    S  summary: the draft beside corpus ranges (description, never pass or fail)
    A  cleaning            B  quoted values          C  rhythm          D  patterns
       (A to D are textnum 1.1: same counts, same text, same JSON keys)
    E  passages to reread  F  headline numbers       G  --diff inventory
    H  acronyms, floats and references, captions, term variants, passive voice

README.md, next to this file, says exactly what is counted and where the counts are known to
be wrong.

Python 3.9 standard library only.  One file, one process, deterministic, no network.  The input
is treated as data: nothing in it is executed, and no file outside the directory of the main
file is read.
"""
import argparse
import bisect
import json
import os
import re
import sys

VERSION = '1.1'

# Control characters that keep line numbers and structure through the cleaning.  The first
# three count as white space for the regular expressions.
SOFT = '\v'        # a line break of the source that does not end a paragraph
PARA = '\x1e'      # a paragraph break that is not a blank line (heading, \item, \par)
GONE = '\x1f'      # a block was removed here (comment, float, definition)
MO, MC = '\ue002', '\ue003'      # around the text of an inline formula
HO, HC = '\ue004', '\ue005'      # around the index of a heading
CITE = '\ue007'    # a citation was here
ITEM = '\ue008'    # the paragraph is a list item
APPX = '\ue009'    # \appendix
ABSM = '\ue00a'    # the abstract was here
ASYM = '\ue010'    # asymmetric uncertainties were here (^{+a}_{-b})
UNK = '\u2c6e'     # prefix of a macro that the tool does not know
DMASK = '\ue030'   # a digit that must not be counted
PRIVATE = (SOFT, PARA, GONE, MO, MC, HO, HC, CITE, ITEM, APPX, ABSM, ASYM, UNK, DMASK)
BLANK_RE = re.compile(r'\n[ \t\v\x1f]*\n')
BREAK_RE = re.compile(r'(?:\n[ \t\v\x1f]*\n|\x1e)\s*')


# ----------------------------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------------------------
def breaks(t):
    """The number of line breaks in t, soft ones included."""
    return t.count('\n') + t.count(SOFT)


def keep(old, new):
    """new, changed so that it holds exactly as many line breaks as old."""
    d = breaks(old) - breaks(new)
    if d < 0:
        new = new.replace('\n', ' ').replace(SOFT, ' ')
        d = breaks(old)
    return new + SOFT * d if d > 0 else new


def rsub(pat, repl, s, flags=0):
    """re.sub that keeps the number of line breaks of every replaced piece."""
    return re.sub(pat, lambda m: keep(m.group(0), repl(m) if callable(repl) else m.expand(repl)),
                  s, flags=flags)


def soften(s):
    """A line that held only removed text is not a blank line: make its line break soft."""
    return re.sub(r'(?m)^([ \t\v]*\x1f[ \t\v\x1f]*)\n', lambda m: m.group(1) + SOFT, s)


def tidy(t):
    """One space between words, none before punctuation or after an opening bracket."""
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'\s+([,.;:!?)\]])', r'\1', t)
    t = re.sub(r'([(\[])\s+', r'\1', t)
    t = re.sub(r'\(\s*\)|\[\s*\]', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def skip_ws(s, i):
    """The index of the first character at or after i that is not white space."""
    n = len(s)
    while i < n and s[i] in ' \t\n\v\x1f':
        i += 1
    return i


GROUP_TOK = re.compile(r'[\\{}]')


def read_group(s, i):
    """s[i] is '{'.  Return (content, index after the closing brace), or (None, i) when the
    brace is never closed."""
    depth, j, n = 0, i, len(s)
    while True:
        m = GROUP_TOK.search(s, j)
        if not m:
            return None, i
        j = m.start()
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
        if j >= n:
            return None, i


def read_optional(s, i):
    """An optional argument [..] at s[i]: (content, index after it), or (None, i)."""
    if i < len(s) and s[i] == '[':
        depth, j, n = 0, i, len(s)
        while j < n and j - i < 4000:
            c = s[j]
            if c == '\\':
                j += 2
                continue
            if c == '[':
                depth += 1
            elif c == ']':
                depth -= 1
                if depth == 0:
                    return s[i + 1:j], j + 1
            elif c == '{':
                g, j2 = read_group(s, j)
                if g is None:
                    return None, i
                j = j2
                continue
            j += 1
    return None, i


def replace_command(s, names, nargs, fn, optional=True):
    """Replace every \\name*[opt]{a1}..{an} by fn(name, args, opts, start); start is the offset
    of the backslash.  A command without all its arguments is left alone."""
    pat = re.compile(r'\\(' + names + r')(?![A-Za-z@])\*?')
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            break
        j, opts, args, ok = m.end(), [], [], True
        if optional:
            while True:
                o, j3 = read_optional(s, skip_ws(s, j))
                if o is None:
                    break
                opts.append(o)
                j = j3
        for _ in range(nargs):
            j2 = skip_ws(s, j)
            a, j3 = read_group(s, j2) if j2 < len(s) and s[j2] == '{' else (None, j2)
            if a is None:
                ok = False
                break
            args.append(a)
            j = j3
        if not ok:
            out.append(s[pos:m.end()])
            pos = m.end()
            continue
        out.append(s[pos:m.start()])
        out.append(keep(s[m.start():j], fn(m.group(1), args, opts, m.start())))
        pos = j
    out.append(s[pos:])
    return ''.join(out)


def replace_envs(s, envs, fn):
    """Replace \\begin{env}...\\end{env} by fn(env, inner, start, inner_start)."""
    pat = re.compile(r'\\begin\s*\{(' + envs + r')\}')
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            break
        e = re.compile(r'\\end\s*\{' + re.escape(m.group(1)) + r'\}').search(s, m.end())
        if not e:
            out.append(s[pos:m.end()])
            pos = m.end()
            continue
        out.append(s[pos:m.start()])
        out.append(keep(s[m.start():e.end()], fn(m.group(1), s[m.end():e.start()], m.start(), m.end())))
        pos = e.end()
    out.append(s[pos:])
    return ''.join(out)


# ----------------------------------------------------------------------------------------
# LaTeX tables
# ----------------------------------------------------------------------------------------
GREEK = {'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'delta': 'δ', 'epsilon': 'ε', 'varepsilon': 'ε',
         'zeta': 'ζ', 'eta': 'η', 'theta': 'θ', 'vartheta': 'θ', 'iota': 'ι', 'kappa': 'κ',
         'lambda': 'λ', 'mu': 'μ', 'nu': 'ν', 'xi': 'ξ', 'pi': 'π', 'varpi': 'π', 'rho': 'ρ',
         'varrho': 'ρ', 'sigma': 'σ', 'varsigma': 'ς', 'tau': 'τ', 'upsilon': 'υ', 'phi': 'φ',
         'varphi': 'φ', 'chi': 'χ', 'psi': 'ψ', 'omega': 'ω', 'Gamma': 'Γ', 'Delta': 'Δ',
         'Theta': 'Θ', 'Lambda': 'Λ', 'Xi': 'Ξ', 'Pi': 'Π', 'Sigma': 'Σ', 'Upsilon': 'Υ',
         'Phi': 'Φ', 'Psi': 'Ψ', 'Omega': 'Ω'}
MATH_SYMBOLS = dict(GREEK)
MATH_SYMBOLS.update({'up' + k: v for k, v in GREEK.items()})
MATH_SYMBOLS.update({'Up' + k.lower(): v for k, v in GREEK.items() if k[0].isupper()})
MATH_SYMBOLS.update({'text' + k: v for k, v in GREEK.items()})
MATH_SYMBOLS.update({
    'pm': '±', 'mp': '∓', 'times': '×', 'cdot': '·', 'div': '÷', 'ge': '≥', 'geq': '≥',
    'geqslant': '≥', 'le': '≤', 'leq': '≤', 'leqslant': '≤', 'gtrsim': '≳', 'lesssim': '≲',
    'approx': '≈', 'sim': '∼', 'simeq': '≃', 'cong': '≅', 'equiv': '≡', 'neq': '≠', 'ne': '≠',
    'll': '≪', 'gg': '≫', 'propto': '∝', 'to': '→', 'rightarrow': '→', 'longrightarrow': '→',
    'Rightarrow': '⇒', 'Longrightarrow': '⇒', 'leftarrow': '←', 'gets': '←', 'leftrightarrow': '↔',
    'Leftrightarrow': '⇔', 'mapsto': '↦', 'infty': '∞', 'partial': '∂', 'nabla': '∇', 'sum': 'Σ',
    'prod': 'Π', 'int': '∫', 'oint': '∮', 'in': '∈', 'notin': '∉', 'subset': '⊂', 'subseteq': '⊆',
    'supset': '⊃', 'cup': '∪', 'cap': '∩', 'forall': '∀', 'exists': '∃', 'ell': 'ℓ', 'hbar': 'ħ',
    'prime': '′', 'dagger': '†', 'dag': '†', 'ast': '*', 'star': '⋆', 'circ': '°', 'degree': '°',
    'textdegree': '°', 'angle': '∠', 'perp': '⊥', 'parallel': '∥', 'mid': '|', 'vert': '|',
    'lvert': '|', 'rvert': '|', 'Vert': '‖', 'lVert': '‖', 'rVert': '‖', 'langle': '⟨',
    'rangle': '⟩', 'lbrace': '{', 'rbrace': '}', 'lbrack': '[', 'rbrack': ']', 'cdots': '…',
    'ldots': '…', 'dots': '…', 'vdots': '…', 'ddots': '…', 'dotsc': '…', 'dotsb': '…',
    'percent': '%', 'otimes': '⊗', 'oplus': '⊕', 'wedge': '∧', 'vee': '∨', 'neg': '¬',
    'emptyset': '∅', 'varnothing': '∅', 'setminus': '\\', 'backslash': '\\', 'bullet': '•',
    'colon': ':', 'slash': '/', 'triangle': 'Δ', 'square': '', 'Box': '', 'Re': 'Re', 'Im': 'Im',
    'aleph': 'ℵ', 'wp': '℘', 'imath': 'i', 'jmath': 'j', 'lt': '<', 'gt': '>', 'textless': '<',
    'textgreater': '>', 'textpm': '±', 'texttimes': '×', 'micro': 'μ', 'angstrom': 'Å', 'AA': 'Å',
    'celsius': '°C', 'lesssim ': '≲', 'uparrow': '↑', 'downarrow': '↓', 'nearrow': '↗',
    'searrow': '↘', 'iff': '⇔', 'implies': '⇒', 'therefore': '∴', 'because': '∵', 'sharp': '#',
    'flat': '♭', 'surd': '√', 'top': '⊤', 'bot': '⊥', 'vdash': '⊢', 'models': '⊨', 'odot': '⊙',
    'sun': '⊙', 'lessgtr': '≶', 'gtrless': '≷', 'doteq': '≐', 'asymp': '≍', 'prec': '≺',
    'succ': '≻', 'land': '∧', 'lor': '∨', 'ni': '∋', 'S': '§', 'P': '¶', 'pounds': '£',
    'copyright': '©', 'tfrac12': '½', 'lsim': '≲', 'gsim': '≳', 'ltsim': '≲', 'gtsim': '≳',
    'lessapprox': '≲', 'gtrapprox': '≳', 'ltap': '≲', 'gtap': '≳', 'simlt': '≲', 'simgt': '≳',
    'lesim': '≲', 'gesim': '≳', 'la': '≲', 'ga': '≳', 'lta': '≲', 'gta': '≳', 'approxeq': '≈',
    'thicksim': '∼', 'thickapprox': '≈', 'nsim': '≁', 'eqsim': '≂', 'coloneqq': ':=',
    'varpropto': '∝', 'leftrightarrows': '⇄', 'rightleftharpoons': '⇌', 'nless': '≮',
    'ngtr': '≯', 'hslash': 'ħ', 'mho': '℧', 'complement': '∁', 'cdotp': '·', 'centerdot': '·',
    'bigcup': '∪', 'bigcap': '∩', 'bigoplus': '⊕', 'bigotimes': '⊗', 'iint': '∬', 'iiint': '∭',
    'checkmark': '✓', 'times ': '×', 'pmb': '', 'lVert ': '‖'})
MATH_FUNCS = set('log ln lg exp sin cos tan cot sec csc sinh cosh tanh arcsin arccos arctan min '
                 'max det dim lim sup inf arg deg Pr gcd mod bmod pmod ker hom erf sgn sign tr Tr '
                 'diag rank argmin argmax'.split())
M_TRANSPARENT = set("""mathrm mathit mathbf mathsf mathtt mathcal mathbb mathfrak mathscr
boldsymbol bm pmb text textrm textit textbf textsf texttt textnormal textup textsc textsl emph
mbox hbox operatorname mathnormal mathds symbf symrm symup mathrel mathbin mathord mathop
mathopen mathclose mathpunct displaystyle textstyle scriptstyle scriptscriptstyle rm it bf sf tt
cal left right big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr Biggl Biggr bigm Bigm middle
limits nolimits nonumber notag ensuremath boldmath unboldmath mathstrut strut xspace Xspace
bar hat tilde vec overline underline dot ddot widehat widetilde overrightarrow overleftarrow
mathring check breve acute grave overbrace underbrace cancel slashed not mathrlap mathllap
mathclap rlap llap smash relax protect nobreak allowbreak normalsize small large tiny
footnotesize scriptsize itshape bfseries upshape normalfont noindent centering displaylimits
cancelto xcancel bcancel uwave uline tiny tfrac12 mathpzc mathbfit bold mathbold vcenter
tabularnewline hline cline toprule midrule bottomrule hfill dfrac1 nolinebreak""".split())
M_SKIP1 = set("""label tag hspace vspace phantom hphantom vphantom color mspace hskip vskip
intertext shortintertext rule raisebox scalebox resizebox""".split())
ACCENT_NAMES = set('c v u H k r t d b'.split())
ACCENT_CHARS = '\'`^"~=.'
UNIT_MACROS = {
    'GeV': 'GeV', 'TeV': 'TeV', 'MeV': 'MeV', 'keV': 'keV', 'eV': 'eV', 'PeV': 'PeV',
    'GeVns': 'GeV', 'TeVns': 'TeV', 'MeVns': 'MeV', 'keVns': 'keV', 'GeVc': 'GeV/c',
    'GeVcc': 'GeV/c²', 'MeVc': 'MeV/c', 'MeVcc': 'MeV/c²', 'TeVc': 'TeV/c', 'TeVcc': 'TeV/c²',
    'GeVcns': 'GeV/c', 'GeVccns': 'GeV/c²', 'gev': 'GeV', 'tev': 'TeV', 'mev': 'MeV', 'kev': 'keV',
    'fbinv': 'fb⁻¹', 'pbinv': 'pb⁻¹', 'nbinv': 'nb⁻¹', 'abinv': 'ab⁻¹', 'mubinv': 'μb⁻¹',
    'ifb': 'fb⁻¹', 'ipb': 'pb⁻¹', 'inb': 'nb⁻¹', 'iab': 'ab⁻¹', 'invfb': 'fb⁻¹', 'invpb': 'pb⁻¹',
    'invab': 'ab⁻¹', 'fb': 'fb', 'pb': 'pb', 'nb': 'nb', 'mb': 'mb', 'mub': 'μb', 'ab': 'ab',
    'mm': 'mm', 'cm': 'cm', 'km': 'km', 'mum': 'μm', 'micron': 'μm', 'um': 'μm', 'nm': 'nm',
    'ns': 'ns', 'ps': 'ps', 'fs': 'fs', 'mus': 'μs', 'ms': 'ms', 'MHz': 'MHz', 'kHz': 'kHz',
    'Hz': 'Hz', 'GHz': 'GHz', 'tesla': 'T', 'Tesla': 'T', 'mrad': 'mrad', 'murad': 'μrad',
    'rad': 'rad', 'invcms': 'cm⁻²s⁻¹', 'percms': 'cm⁻²s⁻¹', 'lumiunits': 'cm⁻²s⁻¹',
    'kV': 'kV', 'mV': 'mV', 'GeVsq': 'GeV²', 'GeVsqc': 'GeV²'}
SI_NAMES = {
    'femto': 'f', 'pico': 'p', 'nano': 'n', 'micro': 'μ', 'milli': 'm', 'centi': 'c', 'deci': 'd',
    'kilo': 'k', 'mega': 'M', 'giga': 'G', 'tera': 'T', 'peta': 'P', 'atto': 'a', 'exa': 'E',
    'meter': 'm', 'metre': 'm', 'second': 's', 'gram': 'g', 'kilogram': 'kg', 'ampere': 'A',
    'kelvin': 'K', 'mole': 'mol', 'candela': 'cd', 'hertz': 'Hz', 'newton': 'N', 'pascal': 'Pa',
    'joule': 'J', 'watt': 'W', 'coulomb': 'C', 'volt': 'V', 'farad': 'F', 'ohm': 'Ω',
    'siemens': 'S', 'weber': 'Wb', 'tesla': 'T', 'henry': 'H', 'celsius': '°C',
    'degreeCelsius': '°C', 'radian': 'rad', 'steradian': 'sr', 'becquerel': 'Bq', 'gray': 'Gy',
    'sievert': 'Sv', 'electronvolt': 'eV', 'barn': 'b', 'minute': 'min', 'hour': 'h', 'day': 'd',
    'degree': '°', 'percent': '%', 'bit': 'bit', 'byte': 'B', 'liter': 'L', 'litre': 'L',
    'tonne': 't', 'dalton': 'Da', 'angstrom': 'Å', 'bar': 'bar', 'clight': 'c', 'per': '/',
    'square': '', 'squared': '²', 'cubic': '', 'cubed': '³', 'of': '', 'year': 'yr',
    'arcminute': '′', 'arcsecond': '″', 'atomicmassunit': 'u', 'lumen': 'lm', 'lux': 'lx',
    'decibel': 'dB', 'neper': 'Np', 'eV': 'eV', 'keV': 'keV', 'MeV': 'MeV', 'GeV': 'GeV',
    'TeV': 'TeV', 'fb': 'fb', 'pb': 'pb', 'nb': 'nb', 'mm': 'mm', 'cm': 'cm', 'km': 'km',
    'um': 'μm', 'nm': 'nm', 'ns': 'ns', 'ps': 'ps', 'fs': 'fs', 'ms': 'ms', 'us': 'μs',
    'Hz': 'Hz', 'kHz': 'kHz', 'MHz': 'MHz', 'GHz': 'GHz', 'kg': 'kg', 'mg': 'mg', 's': 's',
    'm': 'm', 'g': 'g', 'V': 'V', 'kV': 'kV', 'mV': 'mV', 'A': 'A', 'mA': 'mA', 'W': 'W',
    'K': 'K', 'T': 'T', 'J': 'J', 'N': 'N', 'Pa': 'Pa', 'C': 'C', 'F': 'F', 'pF': 'pF',
    'rad': 'rad', 'mrad': 'mrad', 'sr': 'sr', 'mol': 'mol', 'L': 'L', 'l': 'L', 'ml': 'mL',
    'dB': 'dB', 'h': 'h', 'min': 'min', 'd': 'd'}
SI_CMDS = set('SI qty SIrange qtyrange SIlist qtylist num numrange numlist si ang'.split())
TEXT_SYMBOLS = {
    'eg': 'e.g.', 'ie': 'i.e.', 'vs': 'vs.', 'etal': 'et al.', 'cf': 'cf.', 'etc': 'etc.',
    'LaTeX': 'LaTeX', 'TeX': 'TeX', 'BibTeX': 'BibTeX', 'ldots': '…', 'dots': '…',
    'textellipsis': '…', 'textemdash': '—', 'textendash': '–', 'ss': 'ss', 'o': 'o', 'O': 'O',
    'ae': 'ae', 'AE': 'AE', 'oe': 'oe', 'OE': 'OE', 'aa': 'a', 'AA': 'Å', 'l': 'l', 'L': 'L',
    'i': 'i', 'j': 'j', 'textgreater': '>', 'textless': '<', 'textasciitilde': '~',
    'textasciicircum': '^', 'textbackslash': '\\', 'textbar': '|', 'textunderscore': '_',
    'slash': '/', 'S': '§', 'P': '¶', 'dag': '†', 'ddag': '‡', 'copyright': '©',
    'textregistered': '', 'texttrademark': '', 'textquoteleft': '‘', 'textquoteright': '’',
    'textquotedblleft': '“', 'textquotedblright': '”', 'lq': '‘', 'rq': '’', 'textpm': '±',
    'texttimes': '×', 'textmu': 'μ', 'textdegree': '°', 'degree': '°', 'celsius': '°C',
    'percent': '%', 'textperthousand': '‰', 'textbullet': '•', 'textasteriskcentered': '*',
    'textsection': '§', 'pounds': '£', 'euro': '€', 'texteuro': '€', 'newline': ' ',
    'linebreak': ' ', 'quad': ' ', 'qquad': ' ', 'enspace': ' ', 'thinspace': ' ', 'space': ' ',
    'nobreakspace': ' ', 'hfill': ' ', 'hfil': ' ', 'dash': '—', 'mdash': '—', 'ndash': '–',
    'tablename': 'Table', 'figurename': 'Figure'}
TEXT_FONT = set("""textbf textit emph textsl textsc textrm textsf textup textnormal textmd
underline uline mbox hbox makebox fbox framebox text mathrm mathit mathbf mathsf mathcal mathbb
uppercase lowercase MakeUppercase MakeLowercase hl added centerline leftline rightline
textlatin mathtt boldsymbol bm ul so textulc textlf texorpdfstringfirst llap rlap smash
shortstack mathnormal ensuretext""".split())
# name -> (arguments to skip, True if the walk continues into the group that follows)
DROP_ARGS = {
    'vspace': 1, 'hspace': 1, 'includegraphics': 1, 'label': 1, 'bibliographystyle': 1,
    'bibliography': 1, 'pagestyle': 1, 'thispagestyle': 1, 'setcounter': 2, 'addtocounter': 2,
    'setlength': 2, 'addtolength': 2, 'color': 1, 'definecolor': 3, 'hypersetup': 1,
    'title': 1, 'author': 1, 'Title': 1, 'Author': 1, 'Institution': 1, 'Conference': 0, 'affiliation': 1, 'email': 1, 'address': 1, 'date': 1,
    'collaboration': 1, 'preprint': 1, 'pacs': 1, 'keywords': 1, 'thanks': 1, 'institute': 1,
    'altaffiliation': 1, 'homepage': 1, 'orcid': 1, 'affil': 1, 'cmsNoteHeader': 1,
    'phantom': 1, 'hphantom': 1, 'vphantom': 1, 'rule': 2, 'todo': 1, 'index': 1, 'nocite': 1,
    'enlargethispage': 1, 'sout': 1, 'st': 1, 'deleted': 1, 'cancel': 1, 'marginpar': 1,
    'marginnote': 1, 'fixme': 1, 'FIXME': 1, 'TODO': 1, 'graphicspath': 1, 'usepackage': 1,
    'documentclass': 1, 'input': 1, 'include': 1, 'captionsetup': 1, 'pdfbookmark': 2,
    'addcontentsline': 3, 'linespread': 1, 'fontsize': 2, 'newcounter': 1, 'newlength': 1,
    'renewcommand': 2, 'newcommand': 2, 'providecommand': 2, 'hyphenation': 1, 'special': 1,
    'pdfoutput': 0, 'tableofcontents': 0, 'maketitle': 0, 'footnotemark': 0,
    'footnotetext': 1, 'footnote': 1, 'subfigure': 0, 'markboth': 2, 'markright': 1,
    'cline': 1, 'noalign': 1, 'vskip': 0, 'hskip': 0, 'kern': 0, 'mkern': 0, 'mskip': 0,
    'stepcounter': 1, 'refstepcounter': 1, 'numberwithin': 2, 'bibitem': 1, 'tikzset': 1,
    'pgfplotsset': 1, 'sisetup': 1, 'DeclareGraphicsExtensions': 1, 'AtBeginDocument': 1,
    'lstset': 1, 'theoremstyle': 1, 'newtheorem': 2, 'crefname': 3, 'Crefname': 3,
    'subfile': 1, 'ead': 1, 'cortext': 1, 'fntext': 1, 'corref': 1, 'fnref': 1,
    'tnotetext': 1, 'tnoteref': 1, 'journal': 1, 'received': 1, 'accepted': 1, 'published': 1,
    'emailAdd': 1, 'arxivnumber': 1, 'subheader': 1, 'dedicated': 1, 'correspondingauthor': 1,
    'shorttitle': 1, 'shortauthors': 1, 'doublespacing': 0, 'onehalfspacing': 0,
    'ifthenelse': 0, 'boolean': 1, 'equal': 2, 'value': 1, 'the': 0, 'arabic': 1, 'roman': 1,
    'Roman': 1, 'alph': 1, 'Alph': 1}
KEEP_AFTER = {'textcolor': 1, 'colorbox': 1, 'href': 1, 'resizebox': 2, 'scalebox': 1,
              'rotatebox': 1, 'raisebox': 1, 'parbox': 1, 'replaced': 0, 'multicolumn': 2,
              'multirow': 2, 'foreignlanguage': 1, 'adjustbox': 1, 'fcolorbox': 2,
              'cmsTableAlways': 0, 'cmsTablePRL': 0, 'cmsTable': 0, 'hyperref': 0,
              'hyperlink': 1, 'hypertarget': 1, 'minibox': 0, 'selectlanguage': 1}
DROP0 = set("""maketitle tableofcontents centering linenumbers nolinenumbers balance hline
raggedright raggedleft small footnotesize normalsize large Large LARGE huge Huge tiny scriptsize
bf it rm sc em sf tt sl normalfont itshape bfseries upshape scshape slshape mdseries rmfamily
sffamily ttfamily selectfont sloppy fussy xspace Xspace protect relax twocolumngrid
onecolumngrid flushbottom raggedbottom vfil toprule midrule bottomrule today frenchspacing
nonfrenchspacing allowbreak break nobreak null strut ignorespaces unskip displaystyle textstyle
nonumber notag qed indent noindent nopagebreak nolinebreak samepage baselineskip columnwidth
textwidth linewidth textheight paperwidth arraystretch tabcolsep makeatletter makeatother fi
else iftrue iffalse boldmath unboldmath leavevmode global long outer expandafter noexpand
csname endcsname begingroup endgroup bgroup egroup obeylines obeyspaces widetext endwidetext
cmsinstskip endinput hyphenpenalty widowpenalty clubpenalty exhyphenpenalty binoppenalty
relpenalty parindent parskip topsep itemsep doublespacing singlespacing onehalfspacing
nopagebreak columnsep tolerance emergencystretch pretolerance pdfoutput acknowledgments
acknowledgements titlepage endtitlepage footnotesep abovedisplayskip belowdisplayskip
thefootnote thesection thesubsection theequation thefigure thetable thepage Alph alph arabic
roman Roman fnsymbol ttdefault rmdefault sfdefault familydefault normalem tight loose
medmuskip thinmuskip thickmuskip scriptsize interlinepenalty looseness frontmatter mainmatter
backmatter listoffigures listoftables printindex nolimits limits left right inline display
centerline justifying justify flushleft flushright endflushleft endflushright bigl bigr
smallbreak medbreak bigbreak goodbreak filbreak penalty vadjust DeclareRobustCommand
FloatBarrier printbibliography balance flushbottom nolinenumbers hrule vrule appendixpage
restoregeometry newgeometry pagenumbering makeglossaries printglossaries nopagebreak
suppressfloats clearpage medskip boldmath itshape dotfill hrulefill phantomsection
bibliographystyle endfirsthead endhead endfoot endlastfoot""".split())
PARA_CMDS = set('par bigskip medskip smallskip newpage clearpage cleardoublepage pagebreak vfill'.split())
CITE_CMDS = set("""cite citep citealp citealt citeyear citeyearpar citenum Cite Citep parencite
Parencite autocite Autocite footcite footcites cites parencites supercite onlinecite citen
citeNP citeR citeS citeX fullcite footfullcite citeurl cites nocite citetalias citepalias
citealias""".split())
TEXTCITE_CMDS = set('citet Citet citeauthor Citeauthor textcite Textcite citeasnoun citeA citeN citeauthoryear'.split())
REF_CMDS = set("""ref eqref autoref Autoref cref Cref vref Vref pageref nameref subref fref Fref
labelcref namecref crefrange Crefrange cpageref hyperref figref tabref secref eqnref appref
zcref""".split())
ENV_ARGS = {'minipage': 1, 'multicols': 1, 'subfigure': 1, 'subtable': 1, 'adjustwidth': 2,
            'spacing': 1, 'list': 2, 'textblock': 1, 'wrapfigure': 2, 'wraptable': 2,
            'thebibliography': 1, 'CJK': 2, 'adjustbox': 1, 'column': 1, 'block': 1,
            'tabular': 1, 'tabularx': 2, 'array': 1, 'IEEEeqnarray': 1, 'alignat': 1,
            'alignedat': 1, 'tcolorbox': 0, 'savenotes': 0, 'landscape': 0}
MATH_ENVS = (r'equation\*?|align\*?|alignat\*?|eqnarray\*?|multline\*?|gather\*?|flalign\*?|'
             r'displaymath|dmath\*?|dgroup\*?|IEEEeqnarray\*?|empheq|eqnalign')
FLOAT_ENVS = (r'figure\*?|table\*?|sidewaysfigure\*?|sidewaystable\*?|wrapfigure|wraptable|'
              r'SCfigure\*?|algorithm\*?|algorithm2e|longtable\*?|turnpage|teaserfigure|'
              r'supertabular|xtabular|listing\*?|scheme\*?|plate\*?|sidewaystable\*?')
VERB_ENVS = r'comment|verbatim\*?|Verbatim|lstlisting|minted|filecontents\*?|luacode\*?'
DROP_ENVS = (r'thebibliography|tabular\*?|tabularx|tabulary|tikzpicture|picture|pspicture|'
             r'algorithmic|acknowledg[e]?ments?|acks|keywords?|CCSXML|frontmatter|titlepage|'
             r'pgfpicture|axis|scotch|ruledtabular|feynman|fmffile|fmfgraph\*?|overpic|'
             r'tcolorbox|mdframed|highlights|graphicalabstract|keyword|PACS|MSC|dedication|'
             r'authors?|affiliations?|biography')
WRAPPERS = r'subequations|linenomath\*?|widetext|center|sloppypar|spacing|small|appendices|appendix'
HEAD_CMDS = ('part', 'chapter', 'section', 'subsection', 'subsubsection', 'paragraph', 'subparagraph')
HEAD_RE = re.compile(r'\\(?:' + '|'.join(HEAD_CMDS) + r')(?![A-Za-z@])')
BACK_MATTER_RE = re.compile(
    r'^(?:acknowledg[e]?ments?|acknowledg[e]?ments? and .*|note added.*|data availability.*|'
    r'code availability.*|data and code availability.*|code and data availability.*|'
    r'author contributions?.*|credit author.*|declaration of .*|competing interests?.*|'
    r'conflicts? of interests?.*|funding|references|bibliography|the [\w\- ]{1,30}collaboration|'
    r'ai use disclosure|use of (?:generative )?ai.*|declaration of generative ai.*|'
    r'ethics statement|ethical statement|disclosures?)\.?$', re.I)
PROTECTED = set("""begin end item par label ref cite caption footnote section subsection
subsubsection paragraph subparagraph chapter part appendix input include documentclass
usepackage title author abstract maketitle bibliography ensuremath text mbox xspace Xspace
textbf textit emph newcommand renewcommand providecommand def let footnotetext eqref
texorpdfstring ifthenelse Title Author Institution Abstract Conference
address affiliation email date institute collaboration keywords HepParticle HepAntiParticle HepSusyParticle HepGenParticle
HepGenAntiParticle HepGenSusyParticle HepParticleResonance HepProcess frac sqrt left
right textsuperscript textsubscript url href verb hspace vspace""".split())
BUILTIN_DEFS = {
    'HepParticle': (3, None, r'\ensuremath{{#1}_{#2}^{#3}}'),
    'HepAntiParticle': (3, None, r'\ensuremath{\bar{#1}_{#2}^{#3}}'),
    'HepSusyParticle': (3, None, r'\ensuremath{\tilde{#1}_{#2}^{#3}}'),
    'HepGenParticle': (3, None, r'\ensuremath{{#1}_{#2}^{#3}}'),
    'HepGenAntiParticle': (3, None, r'\ensuremath{\bar{#1}_{#2}^{#3}}'),
    'HepGenSusyParticle': (3, None, r'\ensuremath{\tilde{#1}_{#2}^{#3}}'),
    'HepParticleResonance': (4, None, r'\ensuremath{{#1}_{#3}^{#4}}'),
    'HepProcess': (1, None, r'\ensuremath{#1}'),
    'texorpdfstring': (2, None, '#1'),
}
SKIP_INPUT_EXT = ('.bbl', '.pdf_tex', '.pgf', '.tikz', '.aux', '.ind', '.gls', '.toc',
                  '.eps_tex', '.sty', '.cls', '.bib', '.pdf', '.png', '.eps', '.jpg', '.csv',
                  '.dat', '.txt', '.log', '.out', '.py', '.json')
DIM = r'(?:pt|mm|cm|em|ex|in|mu|sp|bp|pc|dd|cc|fil+)'
ASSIGN_RE = re.compile(r'=\s*-?[0-9]*\.?[0-9]+\s*(?:' + DIM + r'\b|\\[A-Za-z@]+)?|=\s*\\[A-Za-z@]+')
DIMGROUP_RE = re.compile(r'\s*[-+]?[0-9]*\.?[0-9]*\s*(?:' + DIM + r'|\\[A-Za-z@]+)\s*')
BAREDIM_RE = re.compile(r'\s*[-+]?[0-9]*\.?[0-9]+\s*(?:' + DIM + r'\b|\\[A-Za-z@]+)'
                        r'(?:\s*(?:plus|minus)\s*[0-9.]+\s*' + DIM + r'\b)*')
OPTLIKE_RE = re.compile(r'[^\]]*(?:=|\\(?:text|column|line)width|[0-9]\s*' + DIM + r'\b|^[htbpH!]+$)')
CMD_RE = re.compile(r'\\([A-Za-z@]+)\*?|\\(.)', re.S)
SUP = str.maketrans('0123456789+-−=()', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾')
SUB = str.maketrans('0123456789+-−=()', '₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎')
SUP_CHARS = set('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾')
SUB_CHARS = set('₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎')
BARE_SCRIPT = set("′*†⋆°±∓'‡")
SIGNED_NUM = re.compile(r'[+\-−±∓]\s*[0-9]*\.?[0-9]+%?')
POWER_NUM = re.compile(r'[+\-−]?[0-9]+(?:\.[0-9]+)?')


OWN_NAMES = (set(MATH_SYMBOLS) | MATH_FUNCS | M_TRANSPARENT | TEXT_FONT | set(TEXT_SYMBOLS) | M_SKIP1
             | set(DROP_ARGS) | set(KEEP_AFTER) | PARA_CMDS | CITE_CMDS | TEXTCITE_CMDS | REF_CMDS | SI_CMDS)


class Counter(dict):
    def add(self, k, n=1):
        self[k] = self.get(k, 0) + n


UNKNOWN = Counter()          # macros the tool did not know, with their number of uses


# ----------------------------------------------------------------------------------------
# reading the files
# ----------------------------------------------------------------------------------------
def strip_comment(line):
    """(text before an unescaped %, True if there was a comment)."""
    i = 0
    while True:
        j = line.find('%', i)
        if j < 0:
            return line, False
        k, nb = j - 1, 0
        while k >= 0 and line[k] == '\\':
            nb += 1
            k -= 1
        if nb % 2 == 0:
            return line[:j], True
        i = j + 1


INPUT_RE = re.compile(
    r'\\(input|include|subfile|subfileinclude)(?![A-Za-z@])[ \t]*(?:\{([^{}]*)\}|([^\s{}\\]+))'
    r'|\\(?:sub)?(?:import|includefrom|inputfrom)\*?[ \t]*\{([^{}]*)\}[ \t]*\{([^{}]*)\}')


class Source(object):
    """One main file with everything it inputs: the text and, for each line of it, the file
    and the line it came from."""

    def __init__(self, path, notes):
        self.root = os.path.dirname(os.path.realpath(path))
        self.files, self.text, self.map, self.notes = [], [], [], notes
        self.missing, self.skipped = [], []
        self._load(os.path.realpath(path), ())

    def name(self, path):
        rel = os.path.relpath(path, self.root)
        return rel if not rel.startswith('..') else os.path.basename(path)

    def _resolve(self, name, cur):
        name = name.strip().strip('"')
        if not name:
            return None
        cands = [name]
        top = os.path.basename(self.root)
        if name.replace('\\', '/').startswith(top + '/'):
            cands.append(name[len(top) + 1:])
        for nm in cands:
            for base in (self.root, cur):
                for ext in ('', '.tex'):
                    p = os.path.realpath(os.path.join(base, nm + ext))
                    if os.path.isfile(p):
                        if os.path.commonpath([p, self.root]) != self.root:
                            self.notes.append('not read (outside the directory of the main file): %s' % name)
                            return None
                        return p
        return None

    def _emit(self, text, fidx, n):
        self.text.append(text)
        self.map.append((fidx, n))

    def _load(self, path, stack):
        if path in stack or len(stack) > 12:
            self.notes.append('not read again (input loop): %s' % self.name(path))
            return
        try:
            if os.path.getsize(path) > 20 * 1024 * 1024:
                self.notes.append('not read (larger than 20 MB): %s' % self.name(path))
                return
            with open(path, encoding='utf-8', errors='replace') as fh:
                raw = fh.read()
        except OSError as e:
            self.notes.append('cannot read %s: %s' % (self.name(path), e))
            return
        raw = raw.replace('\r\n', '\n').replace('\r', '\n').replace('\f', '\n')
        for ch in PRIVATE:
            raw = raw.replace(ch, ' ')
        fidx = len(self.files)
        self.files.append(self.name(path))
        cur = os.path.dirname(path)
        for n, line in enumerate(raw.split('\n'), 1):
            head, had = strip_comment(line)
            if had:
                line = head if head.strip() else GONE
            if '\\endinput' in line:
                self._emit(line.split('\\endinput')[0], fidx, n)
                break
            if '\\' not in line or not INPUT_RE.search(line):
                self._emit(line, fidx, n)
                continue
            buf, pos, followed = '', 0, False
            for m in INPUT_RE.finditer(line):
                buf += line[pos:m.start()]
                pos = m.end()
                if m.group(1):
                    target = m.group(2) if m.group(2) is not None else m.group(3)
                else:
                    target = os.path.join(m.group(4), m.group(5))
                if target.lower().endswith(SKIP_INPUT_EXT):
                    self.skipped.append(target)
                    continue
                p = self._resolve(target, cur)
                if p is None:
                    self.missing.append(target)
                    continue
                if buf.strip():
                    self._emit(buf, fidx, n)
                buf, followed = '', True
                if m.group(1) == 'include':
                    self._emit('', fidx, n)
                self._load(p, stack + (path,))
                if m.group(1) == 'include':
                    self._emit('', fidx, n)
            buf += line[pos:]
            if buf.strip() or not followed:
                self._emit(buf, fidx, n)

    def loc(self, gline):
        """(file name, line) of a line of the joined text, counted from 1."""
        if not self.map:
            return ('?', 0)
        f, n = self.map[max(0, min(gline - 1, len(self.map) - 1))]
        return (self.files[f], n)


# ----------------------------------------------------------------------------------------
# macro definitions and their expansion
# ----------------------------------------------------------------------------------------
DEF_RE = re.compile(
    r'\\(?:(?:re)?newcommand|providecommand|DeclareRobustCommand|newrobustcmd|renewrobustcmd|'
    r'DeclareMathOperator|DeclareDocumentCommand|NewDocumentCommand)\*?'
    r'\s*(?:\{\s*\\([A-Za-z@]+)\s*\}|\\([A-Za-z@]+))\s*(?:\[(\d)\])?\s*(?:\[([^\]]*)\])?\s*(?=\{)')
TEXDEF_RE = re.compile(r'\\(?:[gex]?def)\s*\\([A-Za-z@]+)\s*((?:#\d)*)\s*(?=\{)')
LET_RE = re.compile(r'\\let\s*\\([A-Za-z@]+)\s*=?\s*\\([A-Za-z@]+)')
SIUNIT_RE = re.compile(r'\\DeclareSIUnit\s*(?:\[[^\]]*\])?\s*(?:\{\s*\\([A-Za-z@]+)\s*\}|\\([A-Za-z@]+))\s*(?=\{)')
NEWENV_RE = re.compile(r'\\(?:re)?newenvironment\*?\s*\{[^{}]*\}\s*(?:\[\d\])?\s*(?:\[[^\]]*\])?\s*(?=\{)')
OPAQUE_RE = re.compile(r'\\(?:[gex]?def|(?:re)?newcommand|expandafter|csname|if[A-Za-z@]*|fi|else|catcode|'
                       r'futurelet|afterassignment|@[A-Za-z@]+|[A-Za-z]+@[A-Za-z@]*|begingroup|endgroup|'
                       r'newif|loop|repeat|noexpand|string|meaning|number|romannumeral|the|mathpalette|'
                       r'lower|raise|vbox|ooalign|halign|vcenter|mathchoice)(?![A-Za-z@])|##')


def collect_defs(s, defs, simple=False):
    """Remove macro definitions from s and remember them in defs: name -> (number of
    arguments, default of an optional first argument or None, body), or None for a definition
    that the tool does not expand."""
    def store(name, nargs, default, body, provide=False):
        if name in PROTECTED or (simple and ('@' in name or name in OWN_NAMES)):
            return
        if provide and name in defs:
            return
        body = body.replace('\n', ' ').replace(SOFT, ' ').replace(GONE, ' ')
        bad = OPAQUE_RE.search(body) or any(int(k) > nargs for k in re.findall(r'#(\d)', body))
        if not bad and re.search(r'\\' + re.escape(name) + r'(?![A-Za-z@])', body):
            bad = True                               # a macro that calls itself
        defs[name] = None if bad else (nargs, default, body)

    for kind, pat in (('env', NEWENV_RE), ('new', DEF_RE), ('si', SIUNIT_RE), ('def', TEXDEF_RE)):
        out, pos = [], 0
        if simple:                                   # in a package, only definitions at brace level 0
            marks, levels, depth = [], [], 0
            for t in re.finditer(r'\\.|[{}]', s, re.S):
                if t.group(0) == '{':
                    depth += 1
                elif t.group(0) == '}':
                    depth = max(0, depth - 1)
                else:
                    continue
                marks.append(t.start())
                levels.append(depth)
        while True:
            m = pat.search(s, pos)
            if not m:
                break
            body, j = read_group(s, m.end())
            nested = False
            if simple:
                k = bisect.bisect_left(marks, m.start())
                nested = k > 0 and levels[k - 1] > 0
            if body is None or nested:
                out.append(s[pos:m.end()])
                pos = m.end()
                continue
            if kind == 'env':
                j2 = skip_ws(s, j)
                b2, j3 = read_group(s, j2) if j2 < len(s) and s[j2] == '{' else (None, j)
                j = j3 if b2 is not None else j
            elif kind == 'new':
                head = s[m.start():m.end()]
                if 'DocumentCommand' in head:        # xparse: {spec}{body}
                    spec = body
                    j2 = skip_ws(s, j)
                    body, j3 = read_group(s, j2) if j2 < len(s) and s[j2] == '{' else (None, j)
                    if body is not None:
                        j = j3
                        nm = len(re.findall(r'[mo]', spec))
                        store(m.group(1) or m.group(2), nm, None, body if 'o' not in spec.lower() else '\\csname')
                else:
                    store(m.group(1) or m.group(2), int(m.group(3) or 0), m.group(4), body,
                          provide='providecommand' in head)
            elif kind == 'si':
                store(m.group(1) or m.group(2), 0, None, '\\ensuremath{\\mathrm{' + body + '}}')
            else:
                store(m.group(1), m.group(2).count('#'), None, body)
            out.append(s[pos:m.start()] + keep(s[m.start():j], GONE))
            pos = j
        out.append(s[pos:])
        s = ''.join(out)

    def let(m):
        a, b = m.group(1), m.group(2)
        if a not in PROTECTED and '@' not in a and '@' not in b and a != b:
            defs[a] = defs[b] if b in defs else (0, None, '\\' + b + ' ')
        return GONE
    if not simple:
        s = rsub(LET_RE, let, s)
    return s


def expand(s, defs, maxpass=10):
    """Expand the user's macros in s.  Returns (text, number of expansions)."""
    pat = re.compile(r'\\([A-Za-z@]+)')
    total, limit = 0, max(4 * len(s), len(s) + 2000000)
    live = {k for k, v in defs.items() if v is not None}
    if not live:
        return s, 0
    for _ in range(maxpass):
        out, pos, changed, n = [], 0, 0, len(s)
        while True:
            m = pat.search(s, pos)
            if not m:
                break
            name = m.group(1)
            if name not in live:
                out.append(s[pos:m.end()])
                pos = m.end()
                continue
            nargs, default, body = defs[name]
            j, args, ok = m.end(), [], True
            if j < n and s[j] == '*':
                j += 1
            if nargs:
                if default is not None:
                    o, j2 = read_optional(s, j)
                    args.append(default if o is None else o)
                    j = j2
                while len(args) < nargs:
                    j2 = skip_ws(s, j)
                    if j2 >= n or BLANK_RE.search(s, j, j2 + 1):
                        ok = False
                        break
                    if s[j2] == '{':
                        a, j3 = read_group(s, j2)
                        if a is None:
                            ok = False
                            break
                    elif s[j2] == '\\':
                        mm = CMD_RE.match(s, j2)
                        a, j3 = mm.group(0), mm.end()
                    else:
                        a, j3 = s[j2], j2 + 1
                    args.append(a)
                    j = j3
            if not ok:
                out.append(s[pos:m.end()])
                pos = m.end()
                continue
            rep = body
            if nargs:
                rep = re.sub(r'#(\d)', lambda mm: args[int(mm.group(1)) - 1], body)
            if j < n and s[j].isalpha() and re.search(r'\\[A-Za-z@]+$', rep):
                rep += ' '
            if rep[:1].isalpha() and re.search(r'\\[A-Za-z@]+$', s[max(0, m.start() - 40):m.start()]):
                rep = ' ' + rep
            out.append(s[pos:m.start()])
            out.append(keep(s[m.start():j], rep))
            pos = j
            changed += 1
        out.append(s[pos:])
        s = ''.join(out)
        total += changed
        if not changed or len(s) > limit:
            break
    return s, total


def drop_false_branches(s):
    """\\iffalse ... \\fi and \\if0 ... \\fi are removed; \\ifthenelse{c}{a}{b} becomes a, or b
    when c tests cms@external (the CMS switch between journal and preprint layout)."""
    tok = re.compile(r'\\(if[A-Za-z@]*|fi|else)(?![A-Za-z@])')
    out, pos = [], 0
    for m in re.finditer(r'\\iffalse(?![A-Za-z@])|\\if\s*0(?![0-9])', s):
        if m.start() < pos:
            continue
        depth, j, end = 1, m.end(), None
        while True:
            t = tok.search(s, j)
            if not t:
                break
            j = t.end()
            name = t.group(1)
            if name == 'fi':
                depth -= 1
                if depth == 0:
                    end = j
                    break
            elif name not in ('else', 'iff', 'ifthenelse'):
                depth += 1
        if end is None:
            continue
        out.append(s[pos:m.start()])
        out.append(keep(s[m.start():end], GONE))
        pos = end
    out.append(s[pos:])
    s = ''.join(out)
    for _ in range(6):
        if '\\ifthenelse' not in s:
            break
        s2 = replace_command(s, 'ifthenelse', 3,
                             lambda nm, a, o, st: a[1] if 'cms@external' in a[0] else a[0], optional=False)
        if s2 == s:
            break
        s = s2
    return s


# ----------------------------------------------------------------------------------------
# formulas
# ----------------------------------------------------------------------------------------
def script_arg(c, i):
    """The argument of ^ or _ at c[i:]: (raw text, index after it)."""
    n = len(c)
    while i < n and c[i] in ' \t\n\v':
        i += 1
    if i >= n:
        return '', i
    if c[i] == '{':
        g, j = read_group(c, i)
        return (g, j) if g is not None else ('', i + 1)
    if c[i] == '\\':
        m = CMD_RE.match(c, i)
        j = m.end()
        for _ in range(2):
            if j < n and c[j] == '{':
                g, j2 = read_group(c, j)
                if g is None:
                    break
                j = j2
        return c[i:j], j
    return c[i], i + 1


def math_arg(c, i):
    """One argument of a math command: a group, a command or one character."""
    return script_arg(c, i)


def si_command(name, c, i):
    """A siunitx command at c[i:] -> (plain text, index after it), or None."""
    def args(k):
        j, out = i, []
        for _ in range(k):
            while True:
                o, j2 = read_optional(c, skip_ws(c, j))
                if o is None:
                    break
                j = j2
            j2 = skip_ws(c, j)
            g, j3 = read_group(c, j2) if j2 < len(c) and c[j2] == '{' else (None, j2)
            if g is None:
                return None, i
            out.append(g)
            j = j3
        return out, j

    def num(x):
        x = re.sub(r'\s*\+\s*-\s*|\s*\\pm\s*', ' ± ', x)
        return re.sub(r'\s+', ' ', render_math(x)).strip()

    def unit(u):
        return re.sub(r'\s+', '', render_math(u, si=True))
    if name in ('SI', 'qty'):
        a, j = args(2)
        return None if a is None else (num(a[0]) + ' ' + unit(a[1]), j)
    if name in ('SIrange', 'qtyrange'):
        a, j = args(3)
        return None if a is None else (num(a[0]) + ' to ' + num(a[1]) + ' ' + unit(a[2]), j)
    if name in ('SIlist', 'qtylist'):
        a, j = args(2)
        return None if a is None else (', '.join(num(x) for x in a[0].split(';')) + ' ' + unit(a[1]), j)
    if name == 'num':
        a, j = args(1)
        return None if a is None else (num(a[0]), j)
    if name == 'numrange':
        a, j = args(2)
        return None if a is None else (num(a[0]) + ' to ' + num(a[1]), j)
    if name == 'numlist':
        a, j = args(1)
        return None if a is None else (', '.join(num(x) for x in a[0].split(';')), j)
    if name == 'si':
        a, j = args(1)
        return None if a is None else (unit(a[0]), j)
    if name == 'ang':
        a, j = args(1)
        return None if a is None else (num(a[0]) + '°', j)
    return None


def script_text(r, sup):
    """The text of a superscript or subscript: its digits become Unicode script digits, so
    that they are never read as numbers."""
    r = r.replace(' ', '').replace(ASYM, '')
    if not r:
        return ''
    if all(ch in BARE_SCRIPT for ch in r):
        return r
    t = r.translate(SUP if sup else SUB)
    if all(ch in (SUP_CHARS if sup else SUB_CHARS) for ch in t):
        return t
    return ('^' if sup else '_') + t


def render_math(c, si=False, depth=0):
    """LaTeX math -> plain text in which only quoted values keep ASCII digits."""
    if depth > 14:
        return ''
    out, i, n = [], 0, len(c)
    while i < n:
        ch = c[i]
        if ch == '\\':
            m = CMD_RE.match(c, i)
            if not m:
                i += 1
                continue
            i = m.end()
            name = m.group(1)
            if name is None:
                x = m.group(2)
                if x in ',;:> \n\t~':
                    out.append(' ')
                elif x in '%&#_$':
                    out.append(x)
                elif x == '|':
                    out.append('‖')
                elif x == '\\':
                    o, i2 = read_optional(c, i)
                    i = i2
                    out.append(' ')
                continue
            if si and name in SI_NAMES:
                out.append(SI_NAMES[name])
                continue
            if name in ('left', 'right') and c[i:i + 1] == '.':
                i += 1
                continue
            if name in M_TRANSPARENT:
                continue
            if name in M_SKIP1:
                if name in ('hskip', 'vskip', 'mspace') or c[i:i + 1] != '{' and c[skip_ws(c, i):skip_ws(c, i) + 1] != '{':
                    mm = BAREDIM_RE.match(c, i)
                    if mm:
                        i = mm.end()
                    if name not in ('mspace',):
                        continue
                k = 2 if name in ('rule', 'resizebox') else 1
                for _ in range(k):
                    o, i = read_optional(c, i)
                    j = skip_ws(c, i)
                    if j < n and c[j] == '{':
                        g, j2 = read_group(c, j)
                        if g is not None:
                            i = j2
                if name == 'intertext' or name == 'shortintertext':
                    out.append(' ')
                continue
            if name in ('kern', 'mkern'):
                mm = BAREDIM_RE.match(c, i)
                if mm:
                    i = mm.end()
                continue
            if name in ('frac', 'dfrac', 'tfrac', 'cfrac', 'sfrac', 'nicefrac', 'binom', 'stackrel',
                        'overset', 'underset', 'substack'):
                a, i = math_arg(c, i)
                if name == 'substack':
                    out.append(render_math(a, si, depth + 1))
                    continue
                b, i = math_arg(c, i)
                ra, rb = render_math(a, si, depth + 1).strip(), render_math(b, si, depth + 1).strip()
                if name in ('stackrel', 'overset', 'underset'):
                    out.append(rb)
                elif name == 'binom':
                    out.append('(' + ra + ' ' + rb + ')')
                else:
                    wrap = lambda t: t if re.fullmatch(r'[\w.]*', t) else '(' + t + ')'
                    out.append(wrap(ra) + '/' + wrap(rb))
                continue
            if name == 'sqrt':
                o, i = read_optional(c, i)
                a, i = math_arg(c, i)
                ra = render_math(a, si, depth + 1).strip()
                out.append('√' + (ra if re.fullmatch(r'\w*', ra) else '(' + ra + ')'))
                continue
            if name in ('textcolor', 'colorbox'):
                a, i = math_arg(c, i)
                continue
            if name in SI_CMDS:
                r = si_command(name, c, i)
                if r:
                    out.append(r[0])
                    i = r[1]
                    continue
            if name in ('begin', 'end'):
                j = skip_ws(c, i)
                if j < n and c[j] == '{':
                    g, j2 = read_group(c, j)
                    if g is not None:
                        i = j2
                        if name == 'begin' and g in ENV_ARGS:
                            for _ in range(ENV_ARGS[g]):
                                j = skip_ws(c, i)
                                if j < n and c[j] == '{':
                                    g2, j2 = read_group(c, j)
                                    if g2 is not None:
                                        i = j2
                out.append(' ')
                continue
            if name in ('cite', 'citep', 'citet', 'ref', 'eqref', 'cref', 'Cref', 'autoref'):
                o, i = read_optional(c, i)
                j = skip_ws(c, i)
                if j < n and c[j] == '{':
                    g, j2 = read_group(c, j)
                    if g is not None:
                        i = j2
                continue
            if name in MATH_SYMBOLS:
                out.append(MATH_SYMBOLS[name])
                continue
            if name in UNIT_MACROS:
                out.append(' ' + UNIT_MACROS[name])
                continue
            if name in MATH_FUNCS:
                out.append(name)
                continue
            if name in ('quad', 'qquad', 'enspace', 'thinspace', 'space', 'hfill', 'newline', 'cr'):
                out.append(' ')
                continue
            if name in TEXT_SYMBOLS:
                out.append(TEXT_SYMBOLS[name])
                continue
            if name in DROP0 or name in PARA_CMDS:
                continue
            UNKNOWN.add(name)
            out.append(' ' + UNK + name + ' ')
            continue
        if ch in '_^':
            g, i = script_arg(c, i + 1)
            r1 = render_math(g, si, depth + 1).replace(' ', '')
            tail = ''.join(out[-8:]).rstrip()
            j = i
            while j < n and c[j] in ' \t\n\v':
                j += 1
            if j < n and c[j] in '_^' and c[j] != ch:
                g2, j2 = script_arg(c, j + 1)
                r2 = render_math(g2, si, depth + 1).replace(' ', '')
                if SIGNED_NUM.fullmatch(r1) and SIGNED_NUM.fullmatch(r2) and re.search(r'[0-9)%]$', tail):
                    out.append(' ' + ASYM + ' ')
                    i = j2
                    continue
            if ch == '^' and POWER_NUM.fullmatch(r1) and re.search(r'(?<![0-9.])10$', tail):
                out.append(r1.translate(SUP))
                continue
            out.append(script_text(r1, ch == '^'))
            continue
        if ch == '{':
            g, i2 = read_group(c, i)
            if g is None:
                i += 1
                continue
            out.append(render_math(g, si, depth + 1))
            i = i2
            continue
        if ch == '}' or ch == '$' or ch == MO or ch == MC:
            i += 1
            continue
        if ch in '&~\n\v\x1f\x1e\t':
            out.append(' ')
            i += 1
            continue
        out.append(ch)
        i += 1
    return ''.join(out)


def find_dollar(s, j):
    """s[j] is '$': the index of the closing '$' in the same paragraph, or -1."""
    k, n = j + 1, len(s)
    while k < n:
        c = s[k]
        if c == '\\':
            k += 2
            continue
        if c == '$':
            return k
        if c == PARA or (c == '\n' and BLANK_RE.match(s, k)):
            return -1
        k += 1
    return -1


def eqn_token(inner):
    """EQN with the punctuation that closes the displayed formula."""
    t = re.sub(r'\\(?:label|tag)\s*\{[^{}]*\}|\\nonumber|\\notag', '', inner)
    t = re.sub(r'(?:\\[,;:!]|\\q?quad|\\\\|~|\s|\\end\{[a-z*]+\}|\})+$', '', t)
    return ' EQN' + (t[-1] if t and t[-1] in '.,;:' else '') + ' '


def display_math(s, stats=None):
    """Displayed formulas -> the token EQN."""
    def rep(*a):
        if stats is not None:
            stats.add('equations')
        return eqn_token(a[1])
    s = rsub(r'\\(?:begin|end)\s*\{(?:subequations|linenomath\*?)\}', '', s)
    s = replace_envs(s, MATH_ENVS, rep)

    def rep2(m):
        if stats is not None:
            stats.add('equations')
        return eqn_token(m.group(1))
    s = rsub(r'(?<!\\)\\\[(.*?)\\\]', rep2, s, re.S)
    if '$$' not in s:
        return s
    out, pos, n = [], 0, len(s)
    tok = re.compile(r'\\.|\$\$?', re.S)
    while True:
        m = tok.search(s, pos)
        if not m:
            break
        if m.group(0)[0] == '\\':
            out.append(s[pos:m.end()])
            pos = m.end()
            continue
        if m.group(0) == '$':                       # inline: copy up to its closing $
            k = find_dollar(s, m.start())
            end = k + 1 if k >= 0 else m.end()
            out.append(s[pos:end])
            pos = end
            continue
        k = m.end()                                  # display: up to the next unescaped $$
        while True:
            k = s.find('$$', k)
            if k < 0 or s[k - 1] != '\\':
                break
            k += 2
        if k < 0:
            out.append(s[pos:m.end()])
            pos = m.end()
            continue
        if stats is not None:
            stats.add('equations')
        out.append(s[pos:m.start()])
        out.append(keep(s[m.start():k + 2], eqn_token(s[m.end():k])))
        pos = k + 2
    out.append(s[pos:])
    return ''.join(out)


# ----------------------------------------------------------------------------------------
# running text: LaTeX -> plain text with markers
# ----------------------------------------------------------------------------------------
SPECIAL_RE = re.compile(r'[\\$~{}]')


def conv_text(s, stats):
    """A piece of LaTeX (body, abstract, caption, title) -> plain text.  Inline formulas are
    kept as text between the marks MO and MC; the number of line breaks does not change."""
    s = re.sub(r'(?<=[0-9])\\,(?=[0-9]{3}(?![0-9]))', '', s)
    s = re.sub(r'(?<=[0-9])\{,\}(?=[0-9]{3}(?![0-9]))', ',', s)
    out, i, n = [], 0, len(s)
    last = ' '

    def emit(t, consumed=''):
        nonlocal last
        t = keep(consumed, t) if consumed else t
        if t:
            out.append(t)
            last = t[-1]

    def skip_group(j):
        """Skip white space and one {group}; returns the index after it (j if there is none)."""
        j2 = skip_ws(s, j)
        if j2 < n and s[j2] == '{':
            g, j3 = read_group(s, j2)
            if g is not None:
                return j3
        return j

    def skip_opts(j):
        while True:
            o, j2 = read_optional(s, skip_ws(s, j))
            if o is None:
                return j
            j = j2

    while i < n:
        m = SPECIAL_RE.search(s, i)
        if not m:
            emit(s[i:])
            break
        j = m.start()
        if j > i:
            emit(s[i:j])
        ch = s[j]
        if ch == '~':
            emit(' ')
            i = j + 1
            continue
        if ch in '{}':
            i = j + 1
            continue
        if ch == '$':
            k = find_dollar(s, j)
            if k < 0:
                i = j + 1
                continue
            emit(MO + render_math(s[j + 1:k]) + MC, s[j:k + 1])
            stats.add('inline_math')
            i = k + 1
            continue
        m2 = CMD_RE.match(s, j)
        if not m2:
            i = j + 1
            continue
        k = m2.end()
        name = m2.group(1)
        if name is None:
            x = m2.group(2)
            if x in '%&_#$':
                emit(x)
            elif x in '{}':
                pass
            elif x == '\n':
                emit('\n')
            elif x in ', ;:>\t':
                emit(' ')
            elif x == '\\':
                if s[k:k + 1] == '*':
                    k += 1
                o, k2 = read_optional(s, k)
                emit(' ', s[j:k2])
                k = k2
            elif x == '(':
                e = s.find('\\)', k)
                if e >= 0 and not BLANK_RE.search(s, k, e):
                    emit(MO + render_math(s[k:e]) + MC, s[j:e + 2])
                    stats.add('inline_math')
                    k = e + 2
            elif x == '[':
                e = s.find('\\]', k)
                if e >= 0:
                    emit(eqn_token(s[k:e]), s[j:e + 2])
                    k = e + 2
            elif x in ACCENT_CHARS:
                k2 = k
                while k2 < n and s[k2] == ' ':
                    k2 += 1
                if k2 < n and s[k2] == '{':
                    g, k3 = read_group(s, k2)
                    if g is not None:
                        emit(re.sub(r'\\([ij])\b', r'\1', g).replace('\\', ''), s[j:k3])
                        k = k3
                elif k2 < n and s[k2] == '\\' and s[k2 + 1:k2 + 2] in 'ij':
                    emit(s[k2 + 1])
                    k = k2 + 2
                elif k2 < n and s[k2].isalpha():
                    emit(s[k2])
                    k = k2 + 1
            i = k
            continue
        # ---- a control word
        if name in ('begin', 'end'):
            k2 = skip_ws(s, k)
            env = None
            if k2 < n and s[k2] == '{':
                env, k3 = read_group(s, k2)
                if env is not None:
                    k = k3
            if env == 'math' and name == 'begin':
                e = s.find('\\end{math}', k)
                if e >= 0:
                    emit(MO + render_math(s[k:e]) + MC, s[j:e + 10])
                    i = e + 10
                    continue
            if name == 'begin' and env is not None:
                k = skip_opts(k)
                for _ in range(ENV_ARGS.get(env.rstrip('*'), 0)):
                    k = skip_group(k)
                k = skip_opts(k) if env.rstrip('*') in ('minipage', 'subfigure', 'subtable') else k
            if env == 'document':
                emit('', s[j:k])
            else:
                emit(PARA, s[j:k])
            i = k
            continue
        if name == 'item':
            o, k2 = read_optional(s, skip_ws(s, k))
            if o is not None:
                k = k2
            emit(PARA + ITEM + ' ', s[j:k])
            i = k
            continue
        if name in PARA_CMDS:
            emit(PARA)
            i = k
            continue
        if name in CITE_CMDS or name in TEXTCITE_CMDS:
            k2 = skip_group(skip_opts(k))
            if k2 == k and name not in ('cite',):
                pass
            stats.add('citations')
            textual = name in TEXTCITE_CMDS or re.search(r'(?:\b[Rr]efs?\.?|\b[Rr]eferences?)[\s~]*$', ''.join(out[-3:]))
            emit('REF' if textual else CITE, s[j:k2])
            i = k2
            continue
        if name in REF_CMDS:
            k2 = skip_group(skip_opts(k))
            if name in ('crefrange', 'Crefrange'):
                k2 = skip_group(k2)
            stats.add('references')
            emit('(REF)' if name in ('eqref', 'eqnref') else 'REF', s[j:k2])
            i = k2
            continue
        if name == 'ensuremath':
            k2 = skip_ws(s, k)
            if k2 < n and s[k2] == '{':
                g, k3 = read_group(s, k2)
                if g is not None:
                    emit(MO + render_math(g) + MC, s[j:k3])
                    i = k3
                    continue
            i = k
            continue
        if name in SI_CMDS:
            r = si_command(name, s, k)
            if r:
                emit((' ' if name in ('si',) and last.isalnum() else '') + r[0], s[j:r[1]])
                i = r[1]
                continue
        if name == 'unit':
            k2 = skip_group(k)
            if k2 > k:
                g = s[skip_ws(s, k) + 1:k2 - 1]
                emit((' ' if last.isalnum() else '') + re.sub(r'\s+', '', render_math(g, si=True)), s[j:k2])
                i = k2
                continue
        if name in ('url', 'doi', 'path', 'nolinkurl', 'arxiv', 'eprint'):
            k2 = skip_group(k)
            emit('URL', s[j:k2])
            i = k2
            continue
        if name == 'verb':
            if k < n:
                e = s.find(s[k], k + 1)
                if 0 <= e < k + 300:
                    emit('CODE', s[j:e + 1])
                    i = e + 1
                    continue
            i = k
            continue
        if name in ('texttt', 'lstinline', 'mintinline', 'code', 'textcode'):
            if name == 'mintinline':
                k = skip_group(k)
            k2 = skip_group(skip_opts(k))
            if k2 > k:
                g = s[skip_ws(s, k) + 1:k2 - 1]
                plain = re.sub(r'\\[A-Za-z]+\s*|[{}]', '', g).replace('\\_', '_')
                emit(plain if re.fullmatch(r'[A-Za-z][A-Za-z\- .+]*', plain) else 'CODE', s[j:k2])
                i = k2
                continue
            i = k
            continue
        if name in ('textsuperscript', 'textsubscript', 'up', 'ensuremathsuperscript'):
            k2 = skip_group(k)
            if k2 > k:
                g = render_math(s[skip_ws(s, k) + 1:k2 - 1]).replace(' ', '')
                emit(g.translate(SUP if name != 'textsubscript' else SUB), s[j:k2])
                i = k2
                continue
            i = k
            continue
        if name in TEXT_FONT:
            if name in ('makebox', 'framebox', 'parbox'):
                k = skip_opts(k)
            i = k
            continue
        if name in KEEP_AFTER:
            k2 = skip_opts(k)
            for _ in range(KEEP_AFTER[name]):
                k2 = skip_group(k2)
            emit('', s[j:k2])
            i = k2
            continue
        if name in ('vskip', 'hskip', 'kern', 'mkern', 'mskip'):
            mm = BAREDIM_RE.match(s, k)
            i = mm.end() if mm else k
            continue
        if name in DROP_ARGS:
            k2 = skip_opts(k)
            for _ in range(DROP_ARGS[name]):
                k2 = skip_opts(skip_group(k2))
            emit('', s[j:k2])
            i = k2
            continue
        if name in ACCENT_NAMES:
            if k < n and s[k] == '{':
                g, k3 = read_group(s, k)
                if g is not None and len(g) <= 3:
                    emit(g.replace('\\', ''), s[j:k3])
                    i = k3
                    continue
            elif k < n and s[k] == ' ' and s[k + 1:k + 2].isalpha():
                emit(s[k + 1])
                i = k + 2
                continue
        if name in TEXT_SYMBOLS:
            emit(TEXT_SYMBOLS[name])
            i = k
            continue
        if name in MATH_SYMBOLS:
            emit(MATH_SYMBOLS[name])
            i = k
            continue
        if name in UNIT_MACROS:
            emit(('' if last in ' \t\n\v-/(~' else ' ') + UNIT_MACROS[name])
            i = k
            continue
        known = name in DROP0 or '@' in name
        if not known:
            UNKNOWN.add(name)
        mm = ASSIGN_RE.match(s, k)
        if mm:
            emit('', s[j:mm.end()])
            i = mm.end()
            continue
        o, k2 = read_optional(s, k)
        if o is not None and OPTLIKE_RE.match(o):
            k = k2
        while k < n and s[k] == '{':
            g, k3 = read_group(s, k)
            if g is None or not DIMGROUP_RE.fullmatch(g):
                break
            k = k3
        if known:
            emit('', s[j:k])
        else:
            emit((' ' if last.isalnum() else '') + UNK + name, s[j:k])
        i = k
    t = ''.join(out)
    t = rsub(r'(?:[ \t\v]|\n(?![ \t\v\x1f]*\n))*\ue007', '', t)
    t = t.replace('---', '—').replace('--', '–').replace('``', '“').replace("''", '”')
    t = re.sub(r"(?<![A-Za-z0-9])`", '‘', t)
    return t


# ----------------------------------------------------------------------------------------
# sentences
# ----------------------------------------------------------------------------------------
ABBR = set("""fig figs eq eqs eqn eqns ref refs sec secs sect tab tabs al vs cf no nos dr prof mr
mrs ms st jr chap chaps app apps alg phys rev lett nucl instrum meth approx resp ca viz incl
excl e.g i.e et p.e d.o.f a.u w.r.t c.l c.m a.k.a u.s ph.d vol eds ed pp p collab univ dept
i.i.d n.d.f r.m.s""".split())
SPLIT_RE = re.compile(r'([.!?])([”"’\')\]]*)(\s+)(?=[“"‘\'(\[]*(?:[A-Z0-9\ue002\u2c6e]|[a-z]{1,3}[A-Z]))')
LABEL_BEFORE_CAP = re.compile(
    r'(?:[0-9]|\b(?:bins?|regions?|types?|class|points?|samples?|plan|part|option|case|scenario|'
    r'models?|category|appendix|section|table|figure|panel|step|set|group|vitamin|method))\s+[A-Z]$'
    r'|[0-9][A-Z]$')
NO_WORDS = re.compile(r'\b(?:MATH|EQN|REF|CODE|URL)\b|' + UNK + r'[A-Za-z@]+')
MATHSPAN_RE = re.compile(MO + '([^' + MO + MC + ']*)' + MC)
WORDCH = re.compile(r'[A-Za-z0-9\u00c0-\u024f\u0370-\u03ff\u2c6e]')


def mask_math(t):
    """t with the text of every formula replaced by M's of the same length."""
    return MATHSPAN_RE.sub(lambda m: MO + 'M' * len(m.group(1)) + MC, t)


def split_sentences(par):
    """-> [(offset, text)] for the sentences of a paragraph (formulas still marked)."""
    masked = mask_math(par)
    out, start = [], 0
    for m in SPLIT_RE.finditer(masked):
        if m.group(1) == '.':
            pre = masked[start:m.start(1)]
            w = re.search(r'([A-Za-z][A-Za-z.\-]*)$', pre)
            last = w.group(1) if w else ''
            low = last.lower()
            if last not in ('REF', 'EQN', 'CODE', 'URL') and (low in ABBR or low.rstrip('.') in ABBR):
                continue
            if re.fullmatch(r'[A-Z]', last) and not LABEL_BEFORE_CAP.search(pre):
                continue
            if re.search(r'(?:^|[\s(])(?:[A-Z]\.){1,3}[A-Z]$', pre):
                continue
        out.append((start, par[start:m.end(2)]))
        start = m.end()
    out.append((start, par[start:]))
    res = []
    for o, t in out:
        plain = NO_WORDS.sub('', mask_math(t).replace('M', ''))
        if re.search(r'[A-Za-z]{2,}', plain):
            lead = len(t) - len(t.lstrip())
            res.append((o + lead, t.strip()))
        elif res and t.strip():
            res[-1] = (res[-1][0], res[-1][1] + ' ' + t.strip())
    return res


def num_view(raw):
    """The sentence with its formulas as text: the view in which numbers are looked for."""
    return tidy(raw.replace(MO, '').replace(MC, '').replace(ITEM, ' ').replace(PARA, ' '))


def word_view(raw):
    """The sentence with every formula that holds a letter replaced by MATH: the view in which
    words are counted and patterns are looked for."""
    out, pos = [], 0
    for m in MATHSPAN_RE.finditer(raw):
        out.append(raw[pos:m.start()])
        pos = m.end()
        c = m.group(1)
        prev = raw[m.start() - 1] if m.start() else ' '
        if not c.strip():
            continue
        if not re.search(r'[A-Za-z\u0370-\u03ff\u2c6e]', c):
            out.append(re.sub(r'\s+', '', c).replace(ASYM, '±'))
        elif UNIT_ONLY_RE.fullmatch(c):
            out.append((' ' if c[0].isspace() or prev.isdigit() else '') + c.strip())
        elif prev.isalnum() and not c[0].isspace():
            continue
        else:
            out.append((' ' if c[0].isspace() else '') + 'MATH' + (' ' if c[-1].isspace() else ''))
    out.append(raw[pos:])
    t = ''.join(out).replace(ITEM, ' ').replace(PARA, ' ').replace('—', ' — ')
    return tidy(t)


def count_words(wv):
    """Tokens with a letter or a digit.  MATH, REF, EQN, CODE and URL count as one word."""
    return sum(1 for tok in wv.split() if WORDCH.search(tok))


# ----------------------------------------------------------------------------------------
# quoted values
# ----------------------------------------------------------------------------------------
NUMCORE = r'(?:[0-9]{1,3}(?:,[0-9]{3})+(?![0-9])|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+'
NUM_RE = re.compile(r'(?<![0-9A-Za-z_\ue030])(?:' + NUMCORE + r')(?![0-9])')
_PFX = r'(?:[yzafpnuμµmcdkMGTPE]|da)?'
UNIT_LIST = [
    r'[kMGTPm]?eV(?:/c[²2]?)?', r'[mμµunpfaz]b', r'[mμµunpfaz]?barns?',
    r'[kcmμµunpf]?m', r'Å', r'microns?', r'[mμµnpf]?s', r'[kMGT]?Hz', r'[mμµnk]?T', r'[mμµk]G',
    r'[mμµn]?K', r'°C?', r'[kmμµnpfM]?V', r'[kmμµnp]?A', r'[kMGmμµn]W',
    r'W(?![\s\-]?(?:bosons?|candidates?|decays?|events?|mass|\+|→|′|and|or))', r'[kMGmμµnpf]J',
    r'[mμµnpf][CF]',
    r'[kMG]?Ω', r'[mμµ]?rad', r'sr', r'deg(?:rees?)?', r'[kmμµn]?g', r'tons?', r'tonnes?',
    r'm?bar', r'[hkMG]?Pa', r'Torr', r'atm', r'[kM]?Gy', r'[mμµ]?Sv', r'[kMGT]?Bq', r'm?Ci',
    r'MIPs?', r'p\.e\.', r'photoelectrons?', r'X[0₀]', r'[kMGTP]B', r'bits?', r'bytes?',
    r'[kMG]?bps', r'[GMk]S/s', r'σ', r'sigma', r'standard deviations?', r's\.d\.',
    r'orders? of magnitude', r'percentage points?', r'times', r'[×x](?!\s?[0-9])', r'fold', r'ppm', r'ppb',
    r'ppt', r'dB', r'px', r'pixels?', r'mol', r'[mμµ][Ll]', r'lit(?:er|re)s?', r'[kM]?Da', r'[kMG]?pc', r'AU', r'ly',
    r'min(?:utes?)?', r'h(?:ours?|rs?)?', r'days?', r'weeks?', r'months?', r'y(?:ears?|rs?)',
    r'[kMG]yr', r'seconds?', r'amu', r'RMS', r'r\.m\.s\.',
    r'inch(?:es)?', r'ft', r'cores?', r'CPU(?:[ \-]?hours?)?', r'GPU(?:[ \-]?hours?)?', r'λ',
    r'ℏ', r'M⊙', r'm[²³]', r'cm[²³]', r'mm[²³]', r'fb⁻¹', r'pb⁻¹', r'ab⁻¹', r'nb⁻¹',
    UNK + r'[A-Za-z@]+']
UNITS = r'(?:' + '|'.join(UNIT_LIST) + r')'
UNIT_RE = re.compile(r'(?:\s?\)\s?|\s?|-(?![A-Za-zμµ](?![A-Za-z])))' + UNITS + r'(?![A-Za-z0-9_^₀-₉′])(?:[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?(?:/c[²2]?(?![A-Za-z]))?')
UNIT_ONLY_RE = re.compile(r'\s*' + UNITS.replace('|' + UNK + r'[A-Za-z@]+', '')
                          + r'(?:[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?(?:/c[²2]?)?(?:\s?[a-zμ]{1,2}[⁺⁻][⁰¹²³⁴⁵⁶⁷⁸⁹]+)?\s*')
PCT_RE = re.compile(r'\s?\)?\s?(?:%|‰|percent\b|per\s?cent\b)')
POW_RE = re.compile(r'[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
SCI_RE = re.compile(r'\s?[×·x✕*]\s?10[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
_ULAB = r'(?:stat|syst|sys|lumi|theo|theory|th|exp|fit|model|scale|pdf|tot|total|mod|bkg|sig|norm)'
UNC_RE = re.compile(
    r'(?:\s?\(' + _ULAB + r'\.?\))?(?:\s?' + UNITS + r'(?![A-Za-z0-9]))?'
    r'(?:\s?[±∓]\s?(?:' + NUMCORE + r')(?:[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?%?|\s?\ue010)'
    r'(?:\s?\(' + _ULAB + r'\.?\)|\s(?:stat|syst|lumi|theo)\b\.?)?', re.I)
COMPACT_UNC_RE = re.compile(r'\([0-9]{1,3}\)')
TRAIL_SCI_RE = re.compile(r'\s?\)?\s?[×·]\s?10[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+')
CHAIN_RE = re.compile(r'(?:\s?(?:, and|, or|,|–|-|−|—|×|to|and|or|through|versus|vs\.?|/)\s?(?:'
                      + NUMCORE + r')(?![0-9])(?:[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?){1,8}')
REL_BEFORE = re.compile(r'(?:[=<>≤≥≈∼~≃≲≳≠≡≪≫∝]|\bof order(?: of)?)\s*[+\-−]?\s*\(?$')
FACTOR_BEFORE = re.compile(r'\b(?:factors?|multiples?) of\s+(?:(?:about|approximately|roughly|nearly|'
                           r'almost|around|up to|at least|more than|over|order|∼|≈|~)\s+)?$', re.I)
YEAR_PREP = re.compile(r'\b(?:in|since|during|until|before|after|from|year|years|early|late|mid|'
                       r'by|between|and|of|through|throughout|for)\s+$', re.I)
COUNT_NOUNS = set("""events tracks particles hits muons electrons photons jets leptons candidates
samples entries points toys pseudoexperiments pseudo-experiments bins parameters neurons nodes
edges epochs iterations steps channels cells modules sensors layers trees units features images
graphs files trials replicas times daughters vertices clusters pixels strips tubes towers
crystals fibers fibres bunches decays pairs triplets objects examples models networks seeds
batches weights dimensions tokens instances configurations tiles pads wires straws""".split())
YEAR_AFTER_STOP = re.compile(r'\s*(?:data|dataset|data-taking|datasets|run|runs|campaign|conditions|'
                             r'detector|operations?|shutdown|upgrade|configuration)\b', re.I)
PTR_DOTTED = (r'(?:Figures?|Figs?\.?|Tables?|Tabs?\.?|Sections?|Secs?\.?|Sects?\.?|Subsections?|'
              r'Equations?|Eqs?\.?|Eqns?\.?|Chapters?|Chaps?\.?|Appendix|Appendices|App\.?|'
              r'Algorithms?|Algs?\.?|Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Definitions?|'
              r'Footnotes?|Listings?|Refs?\.?|References?|Supplementary\s(?:Figures?|Tables?|Notes?))')
PTR_INT = (r'(?:Runs?|Phases?|Tiers?|Levels?|Types?|Stages?|Class|Tunes?|Scenarios?|Benchmarks?|'
           r'Categor(?:y|ies)|Layers?|Stations?|Disks?|Wheels?|Rings?|Sectors?|Options?|Versions?|'
           r'Releases?|Generations?|Regions?|Bins?|Nos?\.|IDs?|Steps?|Points?|Items?|Cases?|Parts?|'
           r'Lines?|Pages?|pp?\.|Columns?|Rows?|Panels?)')
_PN = r'[(\[]?[0-9]+(?:\.[0-9]+)*[a-z]?[)\]]?(?:\([a-z]\))?'
_PNI = r'[(\[]?[0-9]{1,6}[a-z]?[)\]]?(?:\([a-z]\))?'
_PCONN = r'\s?(?:, and|,|and|to|or|–|-|&)\s?'
_NOUNIT = r'(?!\s?(?:%|percent\b|[<>≤≥=≲≳∼≈]|' + UNITS + r'(?![A-Za-z0-9])))'
PTR_RE = re.compile(r'\b' + PTR_DOTTED + r'[\s~]?' + _PN + r'(?:' + _PCONN + _PN + r')*' + _NOUNIT
                    + r'|\b' + PTR_INT + r'[\s~\-]?' + _PNI + r'(?![.][0-9])(?:' + _PCONN + _PNI
                    + r'(?![.][0-9]))*' + _NOUNIT, re.I)
SOFTWARE = """pythia herwig herwig\\+\\+ sherpa geant madgraph mg5 mg5_amc madgraph5_amc@nlo amc@nlo
powheg powheg-box powhegbox delphes fastjet evtgen photos tauola madspin madanalysis madevent
whizard alpgen mcfm fewz top\\+\\+ rivet roofit python pytorch tensorflow keras xgboost lightgbm
scikit-learn sklearn numpy scipy cuda nnpdf cteq mstw mmht msht pdf4lhc lhapdf feynrules
micromegas maddm sarah spheno softsusy prospino resummino hathor dynnlo vbfnlo openloops recola
collier looptools mathematica athena cmssw gaudi dd4hep genie corsika fluka comsol garfield
garfield\\+\\+ cuetp8m1 monash pyhf histfactory minuit tmva onnx onnxruntime exatrkx exa\\.trkx
trackml linux centos ubuntu gcc clang c\\+\\+ fortran cmake matplotlib pandas jax optuna
hepmc lhe pyroot uproot coffea awkward dask spark slurm condor htcondor almalinux scientific\\ linux
el qcdnum hoppet apfel xfitter mcnlo mc@nlo jimmy isajet comphep calchep sushi hdecay
feynhiggs higgsbounds higgssignals higgstools susyhit prophecy4f jhugen superchic starlight
epos dpmjet qgsjet sibyll crmc nuance neut nuwro gibuu marley""".split()
SOFT_CS = r'(?:ROOT|FORM|MATRIX|CT|ACTS|LEP|PETRA|HERA|RIVET|PROFESSOR|COMBINE|MG|CP|A|ATLFAST|CTEQ|GEANT|PYTHIA|HERWIG|SHERPA|POWHEG)'
SOFT_RE = re.compile(r'(?<![A-Za-z])' + UNK + r'?(?:(?i:' + '|'.join(SOFTWARE) + r')|' + SOFT_CS + r')'
                     r'(?:[ \-~]?(?i:v|ver\.?|version)\.?)?[ \-~]?([0-9]+(?:\.[0-9]+)*[a-z]?)(?![0-9])')
VERSION_RE = re.compile(r'\b(?:v|ver\.?|version|release|rev\.?|revision)[ \-~]?([0-9]+(?:\.[0-9]+)*[a-z]?)(?![0-9])',
                        re.I)
ID_RE = re.compile(r'(?:arXiv:\s*)?(?<![0-9.])[0-9]{4}\.[0-9]{4,5}(?:v[0-9]+)?(?![0-9])'
                   r'|\b[a-z\-]+(?:\.[A-Z]{2})?/[0-9]{7}\b|\b10\.[0-9]{4,9}/\S+|https?://\S+|www\.\S+')
MULTIDOT_RE = re.compile(r'(?<![0-9.])[0-9]+(?:\.[0-9]+){2,}(?![0-9])')
YEARRANGE_RE = re.compile(r'(?<![0-9.,])(?:19|20)[0-9]{2}(?:\s?[–\-/]\s?(?:(?:19|20)[0-9]{2}|[0-9]{2}))+(?![0-9.,])')
GLUED_RE = re.compile(r'[A-Za-z0-9_]+(?:\.[0-9]+)*')
HYPH_RE = re.compile(r'(?<=[A-Za-z\ue030])-([0-9]+(?:\.[0-9]+)*)(?![0-9])')
ORD_RE = re.compile(r'(?<![0-9.])[0-9]+(?:st|nd|rd|th)\b')
DIMEN_RE = re.compile(r'(?<![0-9.])[0-9]D\b')
PAREN_RE = re.compile(r'(?<![0-9])\(\s*[0-9]{1,2}[a-z]?\s*\)')
RESON_RE = re.compile(r'(?<=[A-Za-zΑ-ωℓ*′\'⁺⁻⁰±₀-₉])\([0-9]{3,5}\)' + _NOUNIT)
SMALL_WORDS = re.compile(
    r'\b(?:zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|'
    r'fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|'
    r'ninety|hundreds?|thousands?|millions?|billions?|dozens?|twice|thrice|twofold|threefold|'
    r'fourfold|fivefold|tenfold|half(?!-)|halves|(?:one|two|three)[ -](?:thirds?|quarters?|'
    r'fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|half)|'
    r'a (?:third|quarter|fourth|fifth|sixth|seventh|eighth|ninth|tenth) of)\b', re.I)
CLASSES = ('a', 'b', 'c', 'd')
CLASS_NAME = {'a': 'value with uncertainty', 'b': 'percent', 'c': 'with a unit or a decimal',
              'd': 'other numerals'}


POINTS_RE = re.compile(r'\s?points?\b')
GLUED_KM_RE = re.compile(r'[kM](?![A-Za-z0-9_^₀-₉′])')


def find_values(t, points_unit=False):
    """The quoted values of a sentence (formulas as text).  Returns (values, small, skipped):
    values is a list of (class, text); small lists small integers and number words, which are
    not quoted values; skipped lists (reason, text) for numerals that are never counted."""
    w = t.replace('+/-', '±').replace('+-', '±').replace('\u00b1', '±')
    w = re.sub(r'(?<![A-Za-z0-9_.])([0-9]+(?:\.[0-9]+)?)[eE]([-+]?[0-9]+)(?![A-Za-z0-9_])',
               lambda m: m.group(1) + '×10' + m.group(2).lstrip('+').translate(SUP), w)
    w = re.sub(r'([\[(])([0-9]{1,3}),([0-9]{3})([\])])', r'\1\2, \3\4', w)      # [550,850] is an interval
    w = re.sub(r'(?<=[0-9])\s?x\s?(?=[0-9])', ' × ', w)                         # 30x30x140 mm
    chars = list(w)
    skipped = []

    def mask(a, b, reason, text=None):
        if any(c.isdigit() and c in '0123456789' for c in chars[a:b]):
            skipped.append((reason, (text if text is not None else w[a:b]).strip()))
        for k in range(a, b):
            if chars[k] in '0123456789':
                chars[k] = DMASK

    for m in ID_RE.finditer(w):
        mask(m.start(), m.end(), 'id')
    for m in MULTIDOT_RE.finditer(w):
        mask(m.start(), m.end(), 'name')
    for m in PTR_RE.finditer(w):
        mask(m.start(), m.end(), 'pointer')
    for m in SOFT_RE.finditer(w):
        mask(m.start(1), m.end(1), 'name', m.group(0))
    for m in VERSION_RE.finditer(w):
        mask(m.start(1), m.end(1), 'name', m.group(0))
    cur = ''.join(chars)
    for m in GLUED_RE.finditer(cur):
        tok = m.group(0)
        fl = re.search(r'[A-Za-z_]', tok)
        if fl and re.search(r'[0-9]', tok[fl.start():]):
            # digits glued behind a letter are part of a name (CP5, NNPDF3.1, fig01_a)
            a = m.start() + fl.start()
            mask(a, m.end(), 'name', tok)
    for m in HYPH_RE.finditer(''.join(chars)):
        after = w[m.end():m.end() + 24]
        if not (UNIT_RE.match(after) or PCT_RE.match(after)):
            mask(m.start(1), m.end(1), 'name', w[max(0, m.start() - 12):m.end()])
    for pat, reason in ((ORD_RE, 'ordinal'), (DIMEN_RE, 'name'), (PAREN_RE, 'label'),
                        (RESON_RE, 'name'), (YEARRANGE_RE, 'year')):
        for m in pat.finditer(''.join(chars)):
            if reason == 'year':
                after = w[m.end():m.end() + 24]
                if UNIT_RE.match(after) or PCT_RE.match(after):
                    continue
            mask(m.start(), m.end(), reason)
    cur = ''.join(chars)

    values, small = [], []
    pos, n = 0, len(cur)
    while True:
        m = NUM_RE.search(cur, pos)
        if not m:
            break
        a, e = m.start(), m.end()
        num = m.group(0)
        if cur[e:e + 1] == '.' and cur[e + 1:e + 2] == DMASK:      # the head of a masked number
            pos = e
            continue
        power = False
        mm = POW_RE.match(cur, e)
        if mm:
            e, power = mm.end(), True
        else:
            mm = SCI_RE.match(cur, e)
            if mm:
                e, power = mm.end(), True
        unc = False
        if '.' in num:
            mm = COMPACT_UNC_RE.match(cur, e)
            if mm:
                e, unc = mm.end(), True
        while True:
            mm = UNC_RE.match(cur, e)
            if not mm or mm.end() == e:
                break
            e, unc = mm.end(), True
        if unc:
            mm = TRAIL_SCI_RE.match(cur, e)
            if mm:
                e = mm.end()
        after = cur[e:e + 80]
        before = cur[max(0, a - 40):a]
        pm, um = PCT_RE.match(after), UNIT_RE.match(after)
        if not um and points_unit:
            um = POINTS_RE.match(after)
        if not um:
            um = GLUED_KM_RE.match(after)            # 50k, 1M
        has_pct, has_unit = bool(pm), bool(um)
        if not (has_pct or has_unit):
            ch = CHAIN_RE.match(after)
            if ch:
                rest = after[ch.end():]
                if PCT_RE.match(rest):
                    has_pct = True
                elif UNIT_RE.match(rest) or (points_unit and POINTS_RE.match(rest)):
                    has_unit = True
        text = cur[a:e].strip()
        if has_pct or has_unit:
            ext = (pm or um)
            if ext:
                text = cur[a:e + ext.end()].strip()
        if text.count(')') > text.count('(') and cur[max(0, a - 1):a] == '(':
            text = '(' + text
        text = text.replace(ASYM, '(+/−)').replace(DMASK, '#')
        relation = bool(REL_BEFORE.search(before))
        factor = bool(FACTOR_BEFORE.search(before))
        num = num.replace(',', '') if re.fullmatch(r'[0-9]{1,3}(?:,[0-9]{3})+', num) else num
        is_int = re.fullmatch(r'[0-9]+', num) is not None
        cls = None
        if unc:
            cls = 'a'
        elif has_pct:
            cls = 'b'
        elif has_unit or power or factor or not is_int:
            cls = 'c'
        else:
            v = int(num)
            if len(num) == 4 and 1900 <= v <= 2099 and not relation:
                nxt = re.findall(r"[A-Za-z][A-Za-z\-]*", after[:48])[:3]
                counted = (not 2005 <= v <= 2035 and any(x.lower() in COUNT_NOUNS for x in nxt)
                           and not YEAR_PREP.search(before) and not YEAR_AFTER_STOP.match(after)
                           and re.match(r'\s+[A-Za-z]', after))
                if counted:
                    cls = 'd'
                else:
                    skipped.append(('year', num))
            elif v > 12:
                cls = 'd'
            elif relation and not re.match(r'[A-Za-z\u0370-\u03ff(√]', after):
                cls = 'd'                            # "= 4" is a setting; "= 2π" is a coefficient
            else:
                small.append(num)
        if cls:
            values.append((cls, text))
        pos = max(e, m.end())
    for m in SMALL_WORDS.finditer(w):
        small.append(m.group(0).lower())
    return values, small, skipped


# ----------------------------------------------------------------------------------------
# the document
# ----------------------------------------------------------------------------------------
class Doc(object):
    def __init__(self):
        self.files, self.notes = [], []
        self.units = []        # title, level, part, num, file, line, dropped, parent, runin
        self.paras = []        # unit, kind, file, line, sents
        self.captions = []     # kind, file, line, text, words
        self.footnotes = []    # file, line, text, words
        self.minor = []        # headings below subsection level: (title, file, line)
        self.stats = Counter()
        self.missing, self.skipped_inputs, self.dropped = [], [], []
        self.ndefs = 0
        self.line_check = []
        self.sources = []      # paper_check: (expanded source, Source) of every main file

    # ---- one main file
    def add_root(self, path, defs):
        src = Source(path, self.notes)
        self.files.extend(src.files)
        self.missing.extend(src.missing)
        self.skipped_inputs.extend(src.skipped)
        s = '\n'.join(src.text)
        total_lines = breaks(s)
        m = re.search(r'\\end\s*\{document\}', s)
        if m:
            s = s[:m.start()] + keep(s[m.start():], '')
        s = drop_false_branches(s)
        # definitions in local packages and classes named in the preamble
        seen_pk = set()

        def local_packages(txt, depth):
            pat = r'\\(?:usepackage|RequirePackage|documentclass|LoadClass)\s*(?:\[[^\]]*\])?\s*\{([^{}]*)\}'
            for mm in re.finditer(pat, txt):
                ext = '.cls' if 'lass' in mm.group(0)[:16] else '.sty'
                for nm in mm.group(1).split(','):
                    p = os.path.realpath(os.path.join(src.root, nm.strip() + ext))
                    if p in seen_pk or not os.path.isfile(p) or os.path.commonpath([p, src.root]) != src.root \
                            or os.path.getsize(p) > 3 * 1024 * 1024:
                        continue
                    seen_pk.add(p)
                    try:
                        with open(p, encoding='utf-8', errors='replace') as fh:
                            sub = '\n'.join(strip_comment(L)[0] for L in fh.read().split('\n'))
                    except OSError:
                        continue
                    if depth < 4:
                        local_packages(sub, depth + 1)       # what it loads is defined first
                    local = {}
                    collect_defs(drop_false_branches(sub), local, simple=True)
                    defs.update(local)
                    self.stats.add('local_packages')
        local_packages(s, 0)
        before = len(defs)
        s = collect_defs(s, defs)
        defs.update(BUILTIN_DEFS)
        self.ndefs += len(defs) - before
        s, nexp = expand(s, defs)
        self.stats.add('expansions', nexp)
        s = collect_defs(s, defs)
        s = soften(s)
        s = replace_envs(s, VERB_ENVS, lambda *a: GONE)
        self.sources.append((s, src))               # paper_check: read later by Inventory

        def gline(pos):
            """The line (of the joined text) of offset pos in the string of the current pass."""
            return 1 + s.count('\n', 0, pos) + s.count(SOFT, 0, pos)

        # ---- abstract
        abstract = []

        def grab_abs(inner, pos):
            if abstract:
                return GONE
            abstract.append((inner, gline(pos)))
            return ABSM
        s = replace_envs(s, r'abstract\*?', lambda nm, inner, st, ist: grab_abs(inner, ist))
        if not abstract:
            s = replace_command(s, 'abstract|Abstract|AtlasAbstract|abstracts', 1,
                                lambda nm, a, o, st: grab_abs(a[0], st + s[st:].find('{') + 1), optional=False)

        # ---- front matter
        mdoc = re.search(r'\\begin\s*\{document\}', s)
        if mdoc:
            b0 = mdoc.end()
            first = HEAD_RE.search(s, b0)
            limit = first.start() if first else b0 + int(0.4 * (len(s) - b0))
            cut = b0
            for pat in (r'\\maketitle(?![A-Za-z@])', r'\\end\s*\{frontmatter\}', r'\\end\s*\{titlepage\}',
                        ABSM, r'\\end\s*\{abstract\}'):
                for mm in re.finditer(pat, s[:limit]):
                    if mm.start() >= b0:
                        cut = max(cut, mm.end())
            s = keep(s[:cut], '') + s[cut:]
        s = s.replace(ABSM, GONE)

        # ---- floats, captions, footnotes
        raw_caps, raw_foots = [], []

        def float_fn(nm, inner, st, ist):
            kind = 'table' if 'tab' in nm else 'algorithm' if 'algorithm' in nm or 'listing' in nm else 'figure'
            if nm == 'turnpage':
                kind = 'table' if '\\begin{table' in inner or '\\begin{tabular' in inner else 'figure'
            self.stats.add('floats')
            nsub = [0]

            def sub_fn(*a):
                nsub[0] += 1
                return GONE
            inner = replace_envs(inner, r'subfigure\*?|subtable\*?|subcaptionblock|subcaptiongroup', sub_fn)
            inner = replace_command(inner, 'subfloat|subcaptionbox|subcaption|subfigure', 1,
                                    lambda nm, a, o, st: sub_fn())
            self.stats.add('subfloats', nsub[0])
            for cm in re.finditer(r'\\(?:top|fig|table|bottom)?caption(?:of\s*\{[^{}]*\})?(?![A-Za-z@])\*?', inner):
                o, j = read_optional(inner, skip_ws(inner, cm.end()))
                j = skip_ws(inner, j)
                if j < len(inner) and inner[j] == '{':
                    g, j2 = read_group(inner, j)
                    if g is not None and g.strip():
                        raw_caps.append((kind, gline(ist + j + 1), g))
            return GONE
        s = replace_envs(s, FLOAT_ENVS, float_fn)
        s = replace_command(s, 'captionof', 2, lambda nm, a, o, st: (raw_caps.append(
            ('table' if 'tab' in a[0] else 'figure', gline(st), a[1])), GONE)[1])
        s = replace_command(s, 'caption|topcaption|figcaption', 1,
                            lambda nm, a, o, st: (raw_caps.append(('figure', gline(st), a[0])), GONE)[1])
        s = replace_envs(s, DROP_ENVS, lambda nm, inner, st, ist: (
            self.dropped.append('environment ' + nm) if nm.startswith('ack') else None, GONE)[1])
        s = replace_command(s, 'footnote|footnotetext', 1,
                            lambda nm, a, o, st: (raw_foots.append((gline(st), a[0])), '')[1])
        s = rsub(r'\\(?:begin|end)\s*\{(?:' + WRAPPERS + r')\}(?:\{[^{}]*\})?',
                 lambda m: APPX if 'appendi' in m.group(0) and 'begin' in m.group(0) else ' ', s)
        s = display_math(s, self.stats)

        # ---- headings
        present = set(re.findall(r'\\(part|chapter|section|subsection|subsubsection|paragraph|subparagraph)'
                                 r'(?![A-Za-z@])', s))
        order = [h for h in HEAD_CMDS if h in present]
        if 'chapter' in present:
            top = HEAD_CMDS.index('chapter')
        elif 'section' in present:
            top = HEAD_CMDS.index('section')
        else:
            top = HEAD_CMDS.index(order[0]) if order else 2
        heads = []

        def head_fn(nm, a, o, st):
            level = max(1, HEAD_CMDS.index(nm) - top + 1) if HEAD_CMDS.index(nm) >= top else 1
            heads.append({'level': level, 'raw': a[0], 'gline': gline(st), 'runin': False})
            return PARA + HO + str(len(heads) - 1) + HC + PARA
        s = replace_command(s, '|'.join(HEAD_CMDS), 1, head_fn)
        s = rsub(r'\\(?:acknowledg[e]?ments?|acks?)(?![A-Za-z@])',
                 lambda m: (heads.append({'level': 1, 'raw': 'Acknowledgments', 'gline': gline(m.start()),
                                         'runin': False}),
                            PARA + HO + str(len(heads) - 1) + HC + PARA)[1], s)
        s = rsub(r'\\appendix(?![A-Za-z@])', PARA + APPX + PARA, s)
        k_app = s.find(APPX)
        g_app = gline(k_app) if k_app >= 0 else 10 ** 9
        if not any(h['level'] == 1 and h['gline'] < g_app and not BACK_MATTER_RE.match(
                re.sub(r'\\[A-Za-z]+|[{}]', '', h['raw']).strip()) for h in heads):
            # run-in headings of letters: \textit{Introduction.---} at the start of a paragraph
            pat = re.compile(
                r'((?:\n[ \t\v\x1f]*\n|\x1e)\s*(?:\\noindent\s*)?)'
                r'(?:\\(?:textit|emph|textbf|textsl|textsc)\s*\{([^{}]{2,80})\}|'
                r'\{\s*\\(?:it|em|bf|sl|sc|itshape|bfseries)(?![A-Za-z])\s*([^{}]{2,80})\})'
                r'(\s*[.:]?\s*(?:---|—|--(?!-))?)')

            def runin(m):
                body = m.group(2) or m.group(3)
                if not (re.search(r'(?:---|—|--)\s*$', body) or re.search(r'---|—|--', m.group(4))):
                    return m.group(0)
                title = re.sub(r'[\s.:\-—]+$', '', body)
                if len(title.split()) > 8 or not title:
                    return m.group(0)
                heads.append({'level': 1, 'raw': title, 'runin': True,
                              'gline': gline(m.start(2) if m.group(2) else m.start(3))})
                return m.group(1) + PARA + HO + str(len(heads) - 1) + HC + PARA
            s = rsub(pat, runin, s)
        s = soften(s)

        if breaks(s) != total_lines:
            self.line_check.append('%s: line numbers may be off by %d' % (
                src.files[0] if src.files else path, breaks(s) - total_lines))

        # ---- convert
        def prep(t):
            return conv_text(display_math(t), self.stats)
        for h in heads:
            title = tidy(prep(re.sub(r'\\label\s*\{[^{}]*\}', '', h['raw'])).replace(MO, '').replace(MC, '')
                         .replace(PARA, ' ').replace(CITE, ''))
            h['title'] = re.sub(UNK, '', title)
            h['file'], h['line'] = src.loc(h['gline'])
        text = conv_text(s, self.stats)
        if breaks(text) != total_lines:
            self.line_check.append('%s: line numbers may be off by %d after conversion' % (
                src.files[0] if src.files else path, breaks(text) - total_lines))
        tstarts = [m.start() for m in re.finditer(r'\n|\v', text)]

        def tline(pos):
            return src.loc(1 + bisect.bisect_left(tstarts, pos))

        if abstract:
            inner, base = abstract[0]
            atext = prep(inner)
            lead = breaks(inner[:len(inner) - len(inner.lstrip())])
            unit = self._unit('Abstract', 0, 'abstract', src.loc(base + lead))
            self._paragraphs(atext, unit, lambda pos, base=base, t=atext: src.loc(base + breaks(t[:pos])),
                             heads=None)
        self._paragraphs(text, None, tline, heads=heads)
        for kind, gl, raw in raw_caps:
            f, ln = src.loc(gl)
            t = prep(re.sub(r'\\footnote\s*\{[^{}]*\}', '', raw))
            self.captions.append({'kind': kind, 'file': f, 'line': ln, 'raw': t})
        for gl, raw in raw_foots:
            f, ln = src.loc(gl)
            self.footnotes.append({'file': f, 'line': ln, 'raw': prep(raw)})

    def _unit(self, title, level, part, loc, runin=False):
        u = {'title': title, 'level': level, 'part': part, 'file': loc[0], 'line': loc[1],
             'dropped': False, 'parent': None, 'runin': runin, 'num': ''}
        self.units.append(u)
        return len(self.units) - 1

    def _paragraphs(self, text, unit, locate, heads):
        """Split converted text into paragraphs and sentences.  With heads, the heading marks
        in the text open new units; without, everything goes to the given unit."""
        part = 'main' if not any(u['part'] == 'appendix' for u in self.units) else 'appendix'
        if heads is None:
            part = self.units[unit]['part']
        cur, top, drop_level = unit, None, None
        chunks, pos = [], 0
        for m in list(BREAK_RE.finditer(text)) + [None]:
            a, b = pos, (m.start() if m else len(text))
            pos = m.end() if m else b
            if text[a:b].strip():
                chunks.append((a, b))
        groups = []            # [unit, kind, a, b]
        fresh = True           # no paragraph yet since the last heading
        for a, b in chunks:
            t = text[a:b]
            if APPX in t:
                part = 'appendix'
                t = t.replace(APPX, ' ')
                if not t.strip():
                    continue
            hm = re.fullmatch(r'\s*' + HO + r'(\d+)' + HC + r'\s*', t)
            if hm and heads is not None:
                h = heads[int(hm.group(1))]
                title = h['title']
                if h['level'] >= 3:
                    self.minor.append((title, h['file'], h['line']))
                    fresh = True
                    continue
                if re.match(r'appendi(?:x|ces)\b', title, re.I):
                    part = 'appendix'
                cur = self._unit(title or '(untitled)', h['level'], part, (h['file'], h['line']), h['runin'])
                u = self.units[cur]
                if h['level'] == 1:
                    top = cur
                    drop_level = None
                else:
                    u['parent'] = top
                    if drop_level == 2:
                        drop_level = None
                if BACK_MATTER_RE.match(title.strip()):
                    drop_level = h['level'] if drop_level is None else min(drop_level, h['level'])
                    self.dropped.append('section "%s" (%s:%d)' % (title, h['file'], h['line']))
                if drop_level is not None:
                    u['dropped'] = True
                fresh = True
                continue
            if HO in t:
                t = re.sub(HO + r'\d+' + HC, ' ', t)
            if cur is None:
                cur = self._unit('(text before the first heading)' if heads else '(no headings)', 1, part,
                                 locate(a))
                top = cur
            if self.units[cur]['dropped']:
                continue
            body = t.replace(ITEM, ' ').strip()
            kind = 'item' if ITEM in t else 'body'
            only_eqn = re.fullmatch(r'(?:EQN[.,;:]?\s*)+', body) is not None
            lower = re.match(r'[a-z]', body) is not None
            if groups and not fresh and groups[-1][0] == cur and kind == 'body' and (only_eqn or lower):
                groups[-1][3] = b
            else:
                groups.append([cur, kind, a, b])
            fresh = False
        for cur, kind, a, b in groups:
            raw = text[a:b].replace(ITEM, ' ').replace(PARA, ' ').replace(APPX, ' ')
            raw = re.sub(HO + r'\d+' + HC, ' ', raw)
            raw2 = re.sub(r'\bEQN(?=\s+(?:[“"‘]|\(\s*)*[A-Z][a-z])', 'EQN.', raw)
            sents = []
            shift = 0
            for o, st in split_sentences(raw2):
                # offsets in raw2 are at most a few characters behind those in raw
                o_raw = max(0, min(len(raw), o - raw2[:o].count('EQN.') + raw[:o].count('EQN.')))
                f, ln = locate(a + o_raw)
                wv = word_view(st)
                sents.append({'file': f, 'line': ln, 'num': num_view(st), 'wv': wv, 'n': count_words(wv)})
            if sents:
                self.paras.append({'unit': cur, 'kind': kind, 'file': sents[0]['file'],
                                   'line': sents[0]['line'], 'sents': sents})

    def number_units(self):
        n1 = n2 = 0
        letter = 0
        for u in self.units:
            if u['level'] == 0 or u['dropped'] or u['title'] in ('(text before the first heading)', '(no headings)'):
                continue
            if u['level'] == 1:
                n2 = 0
                if u['part'] == 'appendix':
                    letter += 1
                    u['num'] = chr(64 + letter) if letter <= 26 else 'A%d' % letter
                else:
                    n1 += 1
                    u['num'] = str(n1)
            else:
                n2 += 1
                p = self.units[u['parent']]['num'] if u['parent'] is not None else ''
                u['num'] = (p + '.' if p else '') + str(n2)


# ----------------------------------------------------------------------------------------
# measuring
# ----------------------------------------------------------------------------------------
def median(v):
    v = sorted(v)
    if not v:
        return None
    k = len(v) // 2
    return v[k] if len(v) % 2 else (v[k - 1] + v[k]) / 2.0


def pct(a, b):
    return round(100.0 * a / b, 1) if b else None


def per1k(a, words):
    return round(1000.0 * a / words, 2) if words else None


def excerpt(t, a=0, b=0, width=150):
    if len(t) <= width:
        return t
    lo = max(0, min(a - width // 3, len(t) - width))
    hi = min(len(t), lo + width)
    return ('…' if lo > 0 else '') + t[lo:hi].strip() + ('…' if hi < len(t) else '')


AUX = set("""is are was were has have had can cannot could will would may might must should do
does did be been being""".split())
THIS_VERBS = AUX | set("""leads allows means makes results provides ensures gives corresponds
requires implies suggests shows indicates enables reduces increases happens occurs includes
represents constitutes contrasts improves yields follows causes motivates informs removes
helps avoids prevents translates reflects confirms demonstrates explains limits applies holds
becomes remains lets keeps leaves needs works arises depends differs comes goes brings sets
puts takes turns serves offers opens raises lowers adds gets seems appears amounts""".split())
# Verbs that are rarely nouns: their presence after a colon marks a clause.
VERB_BASE = set("""leave lack lose find give take make keep hold come go get see add remove contain
provide require depend remain become include describe lie allow follow differ occur exist appear
correspond represent indicate suggest imply reduce improve define determine identify apply enter
carry stay serve tend enable ensure explain reflect affect dominate contribute capture recover
retain preserve perform achieve behave exceed reach grow join fail select assign learn predict
produce begin compare combine connect consist vary agree arise cross recognize rely raise lower
show lead mean yield fall rise turn move pass sit stand stop continue repair repeat replace
resemble scale shift shrink span suffer survive tell treat try vanish violate win choose know
need use start miss denote expect assume obtain observe measure consider compute estimate
propose present introduce demonstrate confirm reveal prefer favor constrain exclude probe
decay scatter interact couple propagate emit absorb collide""".split())


def third_person(v):
    if re.search(r'(?:s|x|z|ch|sh|o)$', v):
        return v + 'es'
    if re.search(r'[^aeiou]y$', v):
        return v[:-1] + 'ies'
    return v + 's'


VERB_3SG = {third_person(v) for v in VERB_BASE} - set(
    'uses needs starts misses shows leads means yields falls rises turns moves passes stands stops '
    'repairs scales shifts spans tries wins decays scatters couples probes measures'.split()) | set(
    'starts shows leads means yields falls rises lacks crosses raises repairs'.split())
FINITE_AUX = set("""is are was were has have had can cannot could will would may might must should
does did""".split())


def has_finite_verb(tokens):
    """True if the first 25 words hold a finite verb (a small lexicon; no parsing)."""
    for i, x in enumerate(tokens[:25]):
        prev = tokens[i - 1] if i else ''
        if prev == 'to':
            continue
        if x in FINITE_AUX or x in VERB_3SG:
            return True
        if x in VERB_BASE and prev not in ('a', 'an', 'the', 'of', 'in', 'for', 'and', 'or', 'its', 'their', 'this'):
            return True
        if i < 3 and x in ('we', 'it', 'they', 'there'):
            return True
    return False


SIGNPOSTS = [('Importantly', False), ('Notably', False), ('Crucially', False),
             ('It is worth noting', False), ('It should be noted', False), ('Interestingly', False),
             ('In summary', False), ('Overall', True), ('Specifically', False), ('In particular', False),
             ('Moreover', False), ('Furthermore', False), ('Additionally', False), ('Here', True)]
TURN_OPENERS = [('However', False), ('But', False), ('Yet', False), ('Still', True),
                ('Of course', False), ('Indeed', False), ('In practice', False)]
HYPE = [
    ('crucial', r'\bcrucial(?:ly)?\b'),
    ('key (adj.)', r'\bkey\s+(?!(?:of|in|for|to|is|are|was|and|or|on|with|from|that|which)\b)[a-z]+|'
                   r'\b(?:is|are|was|were|be|remains?)\s+key\b'),
    ('robust', r'\brobust(?:ly|ness)?\b'), ('comprehensive', r'\bcomprehensive(?:ly)?\b'),
    ('novel', r'\bnovel\b'), ('powerful', r'\bpowerful(?:ly)?\b'), ('seamless', r'\bseamless(?:ly)?\b'),
    ('leverage', r'\bleverag(?:e|es|ed|ing)\b'), ('delve', r'\bdelv(?:e|es|ed|ing)\b'),
    ('underscore', r'\bunderscor(?:e|es|ed|ing)\b'), ('highlight', r'\bhighlight(?:s|ed|ing)?\b'),
    ('showcase', r'\bshowcas(?:e|es|ed|ing)\b'), ('pivotal', r'\bpivotal\b'),
    ('intricate', r'\bintricate(?:ly)?\b|\bintricac(?:y|ies)\b'), ('landscape', r'\blandscapes?\b'),
    ('paradigm', r'\bparadigms?\b'), ('state-of-the-art', r'\bstate[- ]of[- ]the[- ]art\b'),
    ('significantly', r'\bsignificantly\b')]
HYPE = [(k, re.compile(p, re.I)) for k, p in HYPE]
STAT_CONTEXT = re.compile(r'σ|\bsigma\b|\bp[- ]?values?\b|standard deviations?|\bs\.d\.|significance|'
                          r'confidence level|\bC\.?L\.?\b', re.I)
ING_NOT_PARTICIPLE = set("""including excluding during according regarding concerning
notwithstanding nothing something anything everything thing ring string king spring bring sing
wing sting swing ping tracking training learning timing mixing coupling couplings scattering
binning clustering tagging triggering modeling modelling shielding housing spacing crossing
ordering engineering computing processing preprocessing meaning understanding building setting
reading heating cooling bending missing remaining following existing interesting promising
challenging surprising increasing decreasing varying outgoing incoming ongoing overlapping
underlying neighboring neighbouring competing emerging interacting matching fitting sampling
tuning running pointing finding findings being ceiling morning evening casing tubing wiring
cabling cladding coating doping etching sputtering annealing bonding welding plotting
smearing unfolding reweighting weighting sibling siblings offspring""".split())
TAIL_ADVERBS = (r'(?:thus|thereby|hence|therefore|effectively|further|potentially|ultimately|'
                r'simultaneously|consequently|in turn|again|also|often|typically|each|both|all)')
TAIL_RE = re.compile(r',\s+(?:' + TAIL_ADVERBS + r'\s+)?([a-z]+ing)\b(\s+[a-z]+)?')
ENUM_RE = re.compile(r'(?:^|[:;]\s+|\.\s+)[“"(]*(First|Second|Third|Fourth|Fifth|Sixth)(?:,|\s+of all,)'
                     r'|(?:^|[:;]\s+)[“"(]*(Firstly|Secondly|Thirdly|Lastly)\b')
ORDINALS = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth']


def starts_with(wv, phrase, comma):
    t = re.sub(r'^[“"‘\'(\[]+', '', wv)
    if not t.startswith(phrase):
        return False
    rest = t[len(phrase):]
    if comma:
        return rest.startswith(',')
    return not rest or not (rest[0].isalnum() or rest[0] in '-’\'')


def pattern_hits(sent):
    """All pattern hits of one sentence: [(group, sub, start, end)]."""
    wv = sent['wv']
    low = wv.lower()
    hits = []
    # 1 antithesis
    for m in re.finditer(r'\bnot only\b[^.;!?]*?\bbut\b', low):
        hits.append((1, 'not only … but', m.start(), m.end()))
    for m in re.finditer(r'\bnot\s+(?!only\b)(?:[^\s.;:!?]+\s+){0,8}?but\b(?!\s+(?:also|not)\b)', low):
        pre = low[:m.start()].split()
        if pre and pre[-1].strip('(') in ('do', 'does', 'did', 'can', 'could', 'would', 'should', 'will',
                                           'may', 'might', 'must'):
            continue
        if re.match(r'\s+(?:there|it|we|they|this|these|those|that|he|she|one)\b', low[m.end():]):
            continue                                 # "…, but it …" joins two clauses
        hits.append((1, 'not X but Y', m.start(), m.end()))
    for m in re.finditer(r',\s+and not\b', low):
        hits.append((1, ', and not', m.start(), m.end()))
    for m in re.finditer(r',\s+not\b(?!\s+only\b)', low):
        hits.append((1, ', not', m.start(), m.end()))
    for m in re.finditer(r'\brather than\b', low):
        hits.append((1, 'rather than', m.start(), m.end()))
    for m in re.finditer(r'\binstead of\b', low):
        hits.append((1, 'instead of', m.start(), m.end()))
    # 2 dashes
    for m in re.finditer(r'—|(?<=[A-Za-z,)]) – (?=[A-Za-z(])', wv):
        hits.append((2, 'dash', m.start(), m.end()))
    # 3 colon followed by a clause
    for m in re.finditer(r':(?!//)', wv):
        if re.search(r'[0-9]$', wv[:m.start()]) and re.match(r':[0-9]', wv[m.start():]):
            continue
        tail = wv[m.end():]
        tail = re.split(r';', tail)[0]
        toks = tail.split()
        if len([x for x in toks if WORDCH.search(x)]) < 3 or re.match(r'\s*EQN\b', tail):
            hits.append((3, 'colon before a formula or at the end', m.start(), m.end()))
            continue
        if has_finite_verb([x.strip('.,;:()[]“”"\'').lower() for x in toks]):
            hits.append((3, 'colon + clause', m.start(), m.end()))
        else:
            hits.append((3, 'colon + list or phrase', m.start(), m.end()))
    # 4 signposts, 14 turn openers
    for phrase, comma in SIGNPOSTS:
        if starts_with(wv, phrase, comma):
            hits.append((4, phrase + (',' if comma else ''), 0, len(phrase)))
            break
    for phrase, comma in TURN_OPENERS:
        if starts_with(wv, phrase, comma):
            hits.append((14, phrase + (',' if comma else ''), 0, len(phrase)))
            break
    # 5 vocabulary
    for key, pat in HYPE:
        for m in pat.finditer(wv):
            if key == 'significantly' and STAT_CONTEXT.search(sent['num']):
                continue
            hits.append((5, key, m.start(), m.end()))
    # 6 participial tail
    nwords = sent['n']
    if nwords >= 6:
        for m in TAIL_RE.finditer(low):
            w = m.group(1)
            nxt = (m.group(2) or '').strip()
            if w in ING_NOT_PARTICIPLE:
                continue
            if w == 'leading' and nxt != 'to':
                continue
            if w == 'resulting' and nxt not in ('in', 'from'):
                continue
            before = count_words(wv[:m.start()])
            if before * 3 >= 2 * nwords:
                hits.append((6, ', ' + w, m.start(), m.end()))
                break
    # 7 enumeration markers
    for m in ENUM_RE.finditer(wv):
        hits.append((7, (m.group(1) or m.group(2)), m.start(), m.end()))
    if re.search(r'\(i\)', wv) and re.search(r'\(ii\)', wv):
        hits.append((7, '(i) … (ii)', wv.find('(i)'), wv.find('(i)') + 3))
    # 8 This / These
    m = re.match(r'[“"‘\'(\[]*(This|These)\b[\s]+([A-Za-z\-]+)?', wv)
    if m:
        nxt = (m.group(2) or '').lower()
        if nxt in THIS_VERBS:
            hits.append((8, 'bare ' + m.group(1) + ' + verb', 0, m.end()))
        elif nxt:
            hits.append((8, m.group(1) + ' + noun', 0, m.end()))
    # 9 first person
    for m in re.finditer(r'\b(?:we|We|our|Our|us|ours|Ours|ourselves)\b', wv):
        k = m.group(0).lower()
        hits.append((9, 'we' if k == 'we' else 'us' if k in ('us', 'ourselves') else 'our', m.start(), m.end()))
    # 10 questions
    for m in re.finditer(r'\?', wv):
        hits.append((10, '?', m.start(), m.end()))
    # 11 parentheses
    for m in re.finditer(r'\(([^()]*)\)', wv):
        c = m.group(1).strip()
        if not re.search(r'[A-Za-z]', c):
            continue
        if re.fullmatch(r'[a-z]|[ivx]+|[0-9]{1,2}[a-z]?|REF', c):
            hits.append((11, 'label', m.start(), m.end()))
        elif 'REF' in c and len(c.split()) <= 5:
            hits.append((11, 'pointer', m.start(), m.end()))
        elif len(c.split()) == 1:
            hits.append((11, 'one word', m.start(), m.end()))
        else:
            hits.append((11, 'aside', m.start(), m.end()))
    # 12 semicolons, 13 respectively
    for m in re.finditer(r';', wv):
        hits.append((12, ';', m.start(), m.end()))
    for m in re.finditer(r'\brespectively\b', low):
        hits.append((13, 'respectively', m.start(), m.end()))
    return hits


GROUPS = {
    1: ('antithesis frames', None),
    2: ('dashes used as punctuation (— or ---, spaced –)', None),
    3: ('colon followed by a clause', 'colon + clause'),
    4: ('signpost at sentence start', None),
    5: ('hype / LLM-favourite vocabulary', None),
    6: ('participial tail (", …ing" in the last third)', None),
    7: ('"First, … Second, …" enumerations', 'SEQ'),
    8: ('"This/These" openers', None),
    9: ('first person (we / our / us)', None),
    10: ('questions', None),
    11: ('parenthetical asides', 'aside'),
    12: ('semicolons', None),
    13: ('"respectively"', None),
    14: ('turn openers (However, But, Yet, Still, …)', None),
}


def measure(doc, top=10, scope='all'):
    doc.number_units()
    units = doc.units
    in_scope = lambda u: not u['dropped'] and (scope == 'all' or u['part'] == 'main')
    paras = [p for p in doc.paras if in_scope(units[p['unit']])]
    # "points" is a unit only in a paper that speaks of percentage points
    pu = any('percentage point' in s['num'] for p in doc.paras for s in p['sents'])
    for p in doc.paras:
        vals, small, skipped = [], [], []
        for s in p['sents']:
            v, sm, sk = find_values(s['num'], pu)
            s['values'] = v
            vals += v
            small += sm
            skipped += sk
        p['values'], p['small'], p['skipped'] = vals, small, skipped
        p['words'] = sum(s['n'] for s in p['sents'])
        p['lens'] = [s['n'] for s in p['sents']]

    res = {'tool': 'textnum', 'version': VERSION, 'scope': scope, 'files': doc.files,
           'points_is_a_unit': pu}
    words = sum(p['words'] for p in paras)
    sents = [s for p in paras for s in p['sents']]

    # ---------------- A
    secs = []
    for i, u in enumerate(units):
        if u['dropped']:
            continue
        ps = [p for p in doc.paras if p['unit'] == i]
        own = {'paragraphs': len(ps), 'sentences': sum(len(p['sents']) for p in ps),
               'words': sum(p['words'] for p in ps)}
        secs.append({'index': i, 'num': u['num'], 'title': u['title'], 'level': u['level'],
                     'part': u['part'], 'file': u['file'], 'line': u['line'], 'in_scope': in_scope(u),
                     'run_in_heading': u['runin'], 'own': own})
    unk = sorted(UNKNOWN.items(), key=lambda kv: (-kv[1], kv[0]))
    res['A'] = {
        'files_read': doc.files, 'inputs_missing': doc.missing, 'inputs_skipped': doc.skipped_inputs,
        'macro_definitions': doc.ndefs, 'macro_expansions': doc.stats.get('expansions', 0),
        'local_packages_read': doc.stats.get('local_packages', 0),
        'floats_removed': doc.stats.get('floats', 0), 'subfloats_ignored': doc.stats.get('subfloats', 0),
        'display_equations': doc.stats.get('equations', 0),
        'inline_formulas': doc.stats.get('inline_math', 0), 'citations': doc.stats.get('citations', 0),
        'references': doc.stats.get('references', 0), 'dropped': doc.dropped,
        'sections': secs, 'minor_headings': [{'title': t, 'file': f, 'line': ln} for t, f, ln in doc.minor],
        'paragraphs': len(paras), 'item_paragraphs': sum(1 for p in paras if p['kind'] == 'item'),
        'sentences': len(sents), 'words': words, 'captions': len(doc.captions),
        'footnotes': len(doc.footnotes),
        'unknown_macros': [{'name': k, 'uses': v} for k, v in unk[:40]],
        'unknown_macros_total': len(unk),
        'notes': doc.notes + doc.line_check}

    # ---------------- B
    def agg(ps):
        w = sum(p['words'] for p in ps)
        c = {k: 0 for k in CLASSES}
        for p in ps:
            for cls, _ in p['values']:
                c[cls] += 1
        tot = sum(c.values())
        return {'paragraphs': len(ps), 'words': w, 'a': c['a'], 'b': c['b'], 'c': c['c'], 'd': c['d'],
                'values': tot, 'per_1000_words': per1k(tot, w), 'small': sum(len(p['small']) for p in ps)}
    rows = []
    for i, u in enumerate(units):
        if u['dropped']:
            continue
        mine = [p for p in doc.paras if p['unit'] == i]
        kids = [j for j, v in enumerate(units) if v['parent'] == i and not v['dropped']]
        allp = mine + [p for p in doc.paras if p['unit'] in kids]
        if not allp and u['level'] == 2:
            continue
        r = agg(allp if u['level'] <= 1 else mine)
        r.update({'num': u['num'], 'title': u['title'], 'level': u['level'], 'part': u['part'],
                  'file': u['file'], 'line': u['line'], 'in_scope': in_scope(u)})
        rows.append(r)
    parts = {}
    for part in ('abstract', 'main', 'appendix'):
        ps = [p for p in doc.paras if units[p['unit']]['part'] == part and not units[p['unit']]['dropped']]
        if ps:
            parts[part] = agg(ps)
    total = agg(paras)
    n = len(paras)
    cnt = [len(p['values']) for p in paras]
    shares = {'0': pct(sum(1 for c in cnt if c == 0), n), '1-2': pct(sum(1 for c in cnt if 1 <= c <= 2), n),
              '3-5': pct(sum(1 for c in cnt if 3 <= c <= 5), n), '6+': pct(sum(1 for c in cnt if c >= 6), n)}
    dense = sorted([p for p in paras if p['values']],
                   key=lambda p: (-len(p['values']), -len(p['values']) / float(max(1, p['words']))))[:top]

    def first_words(p, k=12):
        return ' '.join(' '.join(s['num'] for s in p['sents']).split()[:k])

    def sec_label(p):
        u = units[p['unit']]
        return ((u['num'] + ' ') if u['num'] else '') + u['title']
    densest = [{'section': sec_label(p), 'file': p['file'], 'line': p['line'], 'values': len(p['values']),
                'words': p['words'], 'first_words': first_words(p),
                'list': [list(v) for v in p['values']]} for p in dense]
    skipc = Counter()
    skipex = {}
    for p in paras:
        for reason, txt in p['skipped']:
            skipc.add(reason)
            skipex.setdefault(reason, [])
            if len(skipex[reason]) < 6 and txt not in skipex[reason]:
                skipex[reason].append(txt)
    smallc = Counter()
    for p in paras:
        for x in p['small']:
            smallc.add(x)
    caps = []
    for c in doc.captions:
        t = tidy(c['raw'].replace(PARA, ' ').replace(ITEM, ' ').replace(CITE, ''))
        numv = num_view(t)
        wv = word_view(t)
        v, sm, sk = find_values(numv, pu)
        caps.append({'kind': c['kind'], 'file': c['file'], 'line': c['line'], 'words': count_words(wv),
                     'values': len(v), 'list': [list(x) for x in v], 'small': len(sm),
                     'first_words': ' '.join(numv.split()[:12])})
    cw = sum(c['words'] for c in caps)
    cv = sum(c['values'] for c in caps)
    cc = {k: sum(1 for c in caps for x in c['list'] if x[0] == k) for k in CLASSES}
    capsum = {'captions': len(caps), 'figure': sum(1 for c in caps if c['kind'] == 'figure'),
              'table': sum(1 for c in caps if c['kind'] == 'table'),
              'other': sum(1 for c in caps if c['kind'] not in ('figure', 'table')),
              'words': cw, 'values': cv, 'a': cc['a'], 'b': cc['b'], 'c': cc['c'], 'd': cc['d'],
              'values_per_caption': round(cv / float(len(caps)), 2) if caps else None,
              'median_values_per_caption': median([c['values'] for c in caps]),
              'per_1000_words': per1k(cv, cw),
              'share_with_a_value': pct(sum(1 for c in caps if c['values']), len(caps)),
              'median_words': median([c['words'] for c in caps]),
              'densest': sorted([c for c in caps if c['values']], key=lambda c: -c['values'])[:top],
              'all': caps}
    foots = []
    for f in doc.footnotes:
        t = tidy(f['raw'].replace(PARA, ' ').replace(ITEM, ' ').replace(CITE, ''))
        v, sm, sk = find_values(num_view(t), pu)
        foots.append({'file': f['file'], 'line': f['line'], 'words': count_words(word_view(t)), 'values': len(v)})
    res['B'] = {
        'classes': CLASS_NAME, 'sections': rows, 'parts': parts, 'total': total,
        'paragraph_shares_percent': shares, 'paragraphs': n,
        'median_values_per_paragraph': median(cnt), 'max_values_in_a_paragraph': max(cnt) if cnt else 0,
        'densest_paragraphs': densest,
        'not_counted': {k: {'count': skipc[k], 'examples': skipex.get(k, [])} for k in sorted(skipc)},
        'small_numbers': {'count': sum(smallc.values()),
                          'per_1000_words': per1k(sum(smallc.values()), words),
                          'most_common': sorted(smallc.items(), key=lambda kv: (-kv[1], kv[0]))[:15]},
        'captions': capsum,
        'footnotes': {'footnotes': len(foots), 'words': sum(f['words'] for f in foots),
                      'values': sum(f['values'] for f in foots)},
        'per_paragraph': [{'section': sec_label(p), 'part': units[p['unit']]['part'], 'kind': p['kind'],
                           'file': p['file'], 'line': p['line'], 'words': p['words'],
                           'values': len(p['values']), 'list': [list(v) for v in p['values']],
                           'small': p['small']} for p in paras]}

    # ---------------- C
    lens = [s['n'] for s in sents]
    ns = len(lens)
    pairs = close = 0
    for p in paras:
        L = p['lens']
        for x, y in zip(L, L[1:]):
            pairs += 1
            close += abs(x - y) <= 3

    def runs(test):
        """Runs of consecutive sentences that pass the test; a heading ends a run."""
        out, cur, last_unit = [], [], None
        for p in paras:
            if p['unit'] != last_unit:
                if len(cur) > 1:
                    out.append(cur)
                cur, last_unit = [], p['unit']
            for s in p['sents']:
                if test(s['n']):
                    cur.append(s)
                else:
                    if len(cur) > 1:
                        out.append(cur)
                    cur = []
        if len(cur) > 1:
            out.append(cur)
        out.sort(key=lambda r: -len(r))
        return [{'length': len(r), 'file': r[0]['file'], 'first_line': r[0]['line'], 'last_line': r[-1]['line'],
                 'words': [s['n'] for s in r]} for r in out[:3]]
    body_ps = [p for p in paras if p['kind'] == 'body' and units[p['unit']]['part'] != 'abstract']
    plen = [len(p['sents']) for p in body_ps]
    res['C'] = {
        'sentences': ns, 'median_words': median(lens), 'mean_words': round(sum(lens) / float(ns), 1) if ns else None,
        'share_le12': pct(sum(1 for x in lens if x <= 12), ns),
        'share_ge30': pct(sum(1 for x in lens if x >= 30), ns),
        'share_ge40': pct(sum(1 for x in lens if x >= 40), ns),
        'monotony_index': pct(close, pairs), 'adjacent_pairs': pairs,
        'longest_runs_shorter_than_15': runs(lambda x: x < 15),
        'longest_runs_longer_than_28': runs(lambda x: x > 28),
        'paragraphs': len(body_ps), 'median_sentences_per_paragraph': median(plen),
        'mean_sentences_per_paragraph': round(sum(plen) / float(len(plen)), 1) if plen else None,
        'share_one_sentence_paragraphs': pct(sum(1 for x in plen if x == 1), len(plen)),
        'median_words_per_paragraph': median([p['words'] for p in body_ps]),
        'per_paragraph': [{'section': sec_label(p), 'kind': p['kind'], 'file': p['file'], 'line': p['line'],
                           'lengths': p['lens']} for p in paras]}

    # ---------------- D
    allhits = {g: [] for g in GROUPS}
    for p in paras:
        for s in p['sents']:
            for g, sub, a, b in pattern_hits(s):
                allhits[g].append((sub, s, a, b, p))
    # enumerations: a First marker followed by a Second marker within the next 12 sentences
    seqs, order_idx = [], {s_id: k for k, s_id in enumerate(id(s) for s in sents)}
    marks = sorted([(order_idx[id(s)], sub, s) for sub, s, a, b, p in allhits[7]
                    if sub in ORDINALS or sub in ('Firstly', 'Secondly', 'Thirdly', 'Lastly')],
                   key=lambda x: x[0])
    firsts = [(k, s) for k, sub, s in marks if sub in ('First', 'Firstly')]
    for k, s in firsts:
        sec = [(k2, s2) for k2, sub2, s2 in marks if sub2 in ('Second', 'Secondly') and k <= k2 <= k + 12]
        if sec:
            seqs.append((s, sec[0][1]))
    D = {}
    for g, (label, headline) in GROUPS.items():
        hits = allhits[g]
        subs = Counter()
        for sub, s, a, b, p in hits:
            subs.add(sub)
        if headline == 'SEQ':
            count = len(seqs)
            ex_src = [('sequence', s2, 0, 0, None) for s1, s2 in seqs] + hits
        elif headline:
            count = subs.get(headline, 0)
            ex_src = [h for h in hits if h[0] == headline]
        else:
            count = len(hits)
            ex_src = hits
        if g in (4, 8, 10, 14):                    # at most one per sentence
            sset = len({id(h[1]) for h in ex_src})
        else:
            sset = len({id(h[1]) for h in ex_src})
        # examples: first hit of each sub-pattern, then the rest
        ex, seen_sub, seen_sent = [], set(), set()
        for h in ex_src:
            if h[0] not in seen_sub and id(h[1]) not in seen_sent:
                ex.append(h)
                seen_sub.add(h[0])
                seen_sent.add(id(h[1]))
        for h in ex_src:
            if len(ex) >= 3:
                break
            if id(h[1]) not in seen_sent:
                ex.append(h)
                seen_sent.add(id(h[1]))
        D[str(g)] = {'pattern': label, 'count': count, 'per_1000_words': per1k(count, words),
                     'sentences_with_it': sset, 'share_of_sentences': pct(sset, ns),
                     'breakdown': dict(sorted(subs.items(), key=lambda kv: (-kv[1], kv[0]))),
                     'examples': [{'file': h[1]['file'], 'line': h[1]['line'], 'what': h[0],
                                   'text': excerpt(h[1]['wv'], h[2], h[3])} for h in ex[:3]]}
    res['D'] = {'words': words, 'sentences': ns, 'patterns': D}
    return res


# ----------------------------------------------------------------------------------------
# the text report
# ----------------------------------------------------------------------------------------
def fmt(v, nd=1):
    if v is None:
        return '-'
    if isinstance(v, float):
        return ('%.' + str(nd) + 'f') % v
    return str(v)


def clip(t, n):
    return t if len(t) <= n else t[:n - 1].rstrip() + '…'


def report(res, top):
    A, B, C, D = res['A'], res['B'], res['C'], res['D']
    L = []
    add = L.append
    add('textnum %s    scope: %s' % (res['version'], 'abstract + sections + appendices' if res['scope'] == 'all'
                                     else 'sections of the main text only'))
    add('files: ' + ', '.join(A['files_read']))
    add('Counts of surface features. Each count has known errors (see README.md); read the examples.')
    add('')
    add('=' * 100)
    add('A. CLEANING')
    add('=' * 100)
    add('macro definitions read: %d (uses expanded: %d, local packages read: %d)' % (
        A['macro_definitions'], A['macro_expansions'], A['local_packages_read']))
    add('removed: %d floats (captions kept apart: %d; %d sub-figures or sub-tables ignored), '
        '%d displayed formulas -> EQN, %d citations, %d cross-references -> REF, %d footnotes (kept apart)' % (
            A['floats_removed'], A['captions'], A['subfloats_ignored'], A['display_equations'], A['citations'],
            A['references'], A['footnotes']))
    add('inline formulas kept as text: %d' % A['inline_formulas'])
    if A['inputs_missing']:
        add('INPUT FILES NOT FOUND: ' + ', '.join(A['inputs_missing']))
    if A['inputs_skipped']:
        add('input files not read (not LaTeX text): ' + ', '.join(A['inputs_skipped']))
    if A['dropped']:
        add('dropped as back matter: ' + '; '.join(A['dropped']))
    for nt in A['notes']:
        add('NOTE: ' + nt)
    if A['unknown_macros']:
        add('macros not known to the tool (kept as one word each; %d names): %s' % (
            A['unknown_macros_total'],
            ', '.join('\\%s×%d' % (u['name'], u['uses']) for u in A['unknown_macros'][:15])))
    add('')
    add('kept text: %d paragraphs (%d of them list items), %d sentences, %d words' % (
        A['paragraphs'], A['item_paragraphs'], A['sentences'], A['words']))
    add('')
    add('%-8s %-52s %-9s %5s %5s %6s   %s' % ('no.', 'heading', 'part', 'par', 'sent', 'words', 'at'))
    for s in A['sections']:
        add('%-8s %-52s %-9s %5d %5d %6d   %s:%d%s' % (
            s['num'] or '-', clip(('  ' if s['level'] == 2 else '') + s['title'], 52), s['part'],
            s['own']['paragraphs'], s['own']['sentences'], s['own']['words'], s['file'], s['line'],
            '' if s['in_scope'] else '   (outside scope)'))
    if A['minor_headings']:
        add('lower headings (titles not counted as text): ' + '; '.join(
            clip(m['title'], 30) for m in A['minor_headings'][:25])
            + (' …' if len(A['minor_headings']) > 25 else ''))
    add('')
    add('=' * 100)
    add('B. QUOTED VALUES IN RUNNING TEXT')
    add('=' * 100)
    add('scope: ' + ('abstract + sections + appendices' if res['scope'] == 'all' else 'sections of the main text')
        + ('; "points" counts as a unit (the paper speaks of percentage points)' if res['points_is_a_unit'] else ''))
    add('a = value with uncertainty   b = percent   c = number with a unit, or a decimal number')
    add('d = other numerals (two or more digits above 12, or an integer after = < > ≤ ≥ ≈ ∼)')
    add('small = integers 0-12 and number words; listed apart, not in "all"')
    add('')
    add('%-8s %-40s %6s %4s %4s %4s %4s %5s %8s %6s' % (
        'no.', 'section', 'words', 'a', 'b', 'c', 'd', 'all', 'per 1000', 'small'))
    for r in B['sections']:
        add('%-8s %-40s %6d %4d %4d %4d %4d %5d %8s %6d%s' % (
            r['num'] or '-', clip(('  ' if r['level'] == 2 else '') + r['title'], 40), r['words'], r['a'], r['b'],
            r['c'], r['d'], r['values'], fmt(r['per_1000_words']), r['small'],
            '' if r['in_scope'] else '   (outside scope)'))
    add('-' * 100)
    for part, r in B['parts'].items():
        add('%-8s %-40s %6d %4d %4d %4d %4d %5d %8s %6d' % (
            '', 'part: ' + part, r['words'], r['a'], r['b'], r['c'], r['d'], r['values'],
            fmt(r['per_1000_words']), r['small']))
    r = B['total']
    add('%-8s %-40s %6d %4d %4d %4d %4d %5d %8s %6d' % (
        '', 'ALL IN SCOPE', r['words'], r['a'], r['b'], r['c'], r['d'], r['values'],
        fmt(r['per_1000_words']), r['small']))
    add('')
    sh = B['paragraph_shares_percent']
    add('paragraphs by number of quoted values (%d paragraphs):  none %s%%   1-2: %s%%   3-5: %s%%   6 or more: %s%%'
        % (B['paragraphs'], fmt(sh['0']), fmt(sh['1-2']), fmt(sh['3-5']), fmt(sh['6+'])))
    add('median per paragraph: %s   largest: %s' % (fmt(B['median_values_per_paragraph']),
                                                    B['max_values_in_a_paragraph']))
    add('')
    add('the %d densest paragraphs:' % len(B['densest_paragraphs']))
    for d in B['densest_paragraphs']:
        add('  %2d values in %3d words  %s:%d  [%s]' % (d['values'], d['words'], d['file'], d['line'],
                                                         clip(d['section'], 34)))
        add('      "%s …"' % d['first_words'])
        add('      ' + clip('  '.join('%s:%s' % (c, t) for c, t in d['list']), 150))
    add('')
    nc = B['not_counted']
    names = {'pointer': 'figure, section, equation or label numbers', 'year': 'years 1900-2099',
             'name': 'names and versions (Pythia 8, CP5, K*(892), 2D)', 'id': 'arXiv numbers, DOIs, URLs',
             'label': 'a bare integer in parentheses', 'ordinal': 'ordinals (1st, 2nd)'}
    if nc:
        add('numerals never counted:')
        for k, v in nc.items():
            add('  %-48s %4d   e.g. %s' % (names.get(k, k), v['count'], clip('; '.join(v['examples']), 70)))
    sm = B['small_numbers']
    add('small integers and number words (apart): %d, %s per 1000 words; most common: %s' % (
        sm['count'], fmt(sm['per_1000_words']), ', '.join('%s×%d' % (k, v) for k, v in sm['most_common'][:10])))
    add('')
    c = B['captions']
    add('CAPTIONS: %d (%d figure, %d table, %d other), %d words, median %s words' % (
        c['captions'], c['figure'], c['table'], c['other'], c['words'], fmt(c['median_words'])))
    if c['captions']:
        add('  quoted values: %d (a %d, b %d, c %d, d %d);  per caption: mean %s, median %s;  per 1000 words: %s'
            % (c['values'], c['a'], c['b'], c['c'], c['d'], fmt(c['values_per_caption'], 2),
               fmt(c['median_values_per_caption']), fmt(c['per_1000_words'])))
        add('  captions with at least one quoted value: %s%%' % fmt(c['share_with_a_value']))
        for d in c['densest']:
            add('  %2d values in %3d words  %s:%d  %s  "%s …"' % (
                d['values'], d['words'], d['file'], d['line'], d['kind'], clip(d['first_words'], 60)))
            add('      ' + clip('  '.join('%s:%s' % (k, t) for k, t in d['list']), 150))
    f = B['footnotes']
    add('FOOTNOTES: %d, %d words, %d quoted values (not in the counts above)' % (
        f['footnotes'], f['words'], f['values']))
    add('')
    add('=' * 100)
    add('C. RHYTHM')
    add('=' * 100)
    add('sentences: %d   words per sentence: median %s, mean %s' % (
        C['sentences'], fmt(C['median_words']), fmt(C['mean_words'])))
    add('share of sentences with at most 12 words: %s%%   at least 30: %s%%   at least 40: %s%%' % (
        fmt(C['share_le12']), fmt(C['share_ge30']), fmt(C['share_ge40'])))
    add('monotony index (adjacent sentences in a paragraph that differ by at most 3 words): %s%% of %d pairs'
        % (fmt(C['monotony_index']), C['adjacent_pairs']))
    for key, label in (('longest_runs_shorter_than_15', 'longest runs of sentences all shorter than 15 words'),
                       ('longest_runs_longer_than_28', 'longest runs of sentences all longer than 28 words')):
        add(label + ':')
        if not C[key]:
            add('  none of two or more')
        for r in C[key]:
            add('  %d sentences  %s:%d-%d  words %s' % (
                r['length'], r['file'], r['first_line'], r['last_line'], ' '.join(map(str, r['words']))))
    add('paragraphs (lists and abstract left out): %d   sentences per paragraph: median %s, mean %s   '
        'one-sentence paragraphs: %s%%   median words: %s' % (
            C['paragraphs'], fmt(C['median_sentences_per_paragraph']), fmt(C['mean_sentences_per_paragraph']),
            fmt(C['share_one_sentence_paragraphs']), fmt(C['median_words_per_paragraph'])))
    add('')
    add('sentence lengths, paragraph by paragraph (i = list item):')
    last = None
    for p in C['per_paragraph']:
        if p['section'] != last:
            add('  [%s]' % clip(p['section'], 80))
            last = p['section']
        add('    %s:%-5d %s%s' % (p['file'], p['line'], 'i ' if p['kind'] == 'item' else '',
                                  ' '.join(map(str, p['lengths']))))
    add('')
    add('=' * 100)
    add('D. PATTERNS   (%d words, %d sentences)' % (D['words'], D['sentences']))
    add('=' * 100)
    for g in sorted(D['patterns'], key=int):
        p = D['patterns'][g]
        add('(%s) %-52s %4d   %5s per 1000 words   in %s%% of sentences' % (
            g, p['pattern'], p['count'], fmt(p['per_1000_words'], 2), fmt(p['share_of_sentences'])))
        if p['breakdown']:
            add('       ' + clip(', '.join('%s: %d' % (k, v) for k, v in p['breakdown'].items()), 140))
        for e in p['examples']:
            add('       %s:%d  [%s]  %s' % (e['file'], e['line'], e['what'], e['text']))
    return '\n'.join(L) + '\n'


def dump(doc):
    L = []
    for p in doc.paras:
        u = doc.units[p['unit']]
        L.append('--- %s:%d  [%s]  %s  values=%d' % (p['file'], p['line'], u['title'], p['kind'], len(p['values'])))
        for s in p['sents']:
            L.append('  %4d  (%d w)  %s' % (s['line'], s['n'], s['num']))
            if s['values']:
                L.append('          -> ' + '  '.join('%s:%s' % (c, t) for c, t in s['values']))
    for c in doc.captions:
        t = num_view(tidy(c['raw'].replace(PARA, ' ')))
        v, sm, sk = find_values(t)
        L.append('--- caption %s:%d (%s)' % (c['file'], c['line'], c['kind']))
        L.append('        ' + t)
        if v:
            L.append('          -> ' + '  '.join('%s:%s' % (k, x) for k, x in v))
    return '\n'.join(L) + '\n'


# ========================================================================================
# ========================================================================================
# paper_check: everything below is added to textnum.  The code above is textnum 1.1 with two
# added lines (Doc.sources) and one name fewer in its list of software names; sections A to D
# are produced by it unchanged.
# ========================================================================================
# ========================================================================================
import decimal
import difflib
import random

CHECK_VERSION = '1.1'
PLACEHOLDERS = ('MATH', 'EQN', 'REF', 'CODE', 'URL')
EDGE = '.,;:!?()[]{}“”"‘’\'`'

# ----------------------------------------------------------------------------------------
# S. corpus ranges
# ----------------------------------------------------------------------------------------
BAND_GROUPS = [
    # key, name in the report, short name, papers
    ('ml', 'ML-method papers', 'ML-method', 'W_TRACK W_NONHELICAL W_UNCERT W_MUONISO W_CALOSIM W_QUIRK'),
    ('prop', 'proposal and phenomenology papers', 'proposal/pheno',
     'W_TOP W_MONOW W_TRIBOSON W_CHARM W_TIME W_HNL'),
    ('own', 'Frankenthal, own voice', 'Frankenthal own', 'A_SAC A_PROC'),
    ('letter', 'CMS letters', 'CMS letters', 'A_IDM A_ETA'),
    ('pre2023', 'written before 2023', 'before 2023', 'A_SAC A_PROC W_UNCERT W_TRIBOSON'),
]
PROFILES = {'ml-method': 'ml', 'proposal': 'prop', 'experimental': 'own', 'letter': 'letter'}
# from the textnum 1.1 reports of the sixteen corpus papers in the five groups (A_SCOUT is in none):
# measure -> group -> (minimum, median, maximum) over the papers of the group
CORPUS_BANDS = {
    'values_per_1000_main': {'ml': (7.29, 12.51, 22.61), 'prop': (13.68, 18.68, 23.57), 'own': (19.62, 23.55, 27.49), 'letter': (22.17, 26.62, 31.06), 'pre2023': (12.13, 16.65, 27.49)},
    'par_share_0': {'ml': (52.9, 63.55, 73.1), 'prop': (36.7, 45.75, 69.6), 'own': (35.5, 42.75, 50.0), 'letter': (0.0, 11.1, 22.2), 'pre2023': (35.5, 57.5, 69.6)},
    'par_share_1_2': {'ml': (12.5, 17.45, 20.0), 'prop': (17.4, 25.5, 36.7), 'own': (25.0, 26.2, 27.4), 'letter': (5.6, 16.7, 27.8), 'pre2023': (17.4, 22.5, 27.4)},
    'par_share_3_5': {'ml': (9.4, 11.85, 18.8), 'prop': (5.8, 17.8, 26.7), 'own': (18.8, 20.7, 22.6), 'letter': (22.2, 36.1, 50.0), 'pre2023': (5.8, 14.4, 22.6)},
    'par_share_6plus': {'ml': (0.0, 7.2, 15.7), 'prop': (0.0, 6.55, 17.5), 'own': (6.2, 10.35, 14.5), 'letter': (27.8, 36.1, 44.4), 'pre2023': (5.0, 6.7, 14.5)},
    'max_in_paragraph': {'ml': (4.0, 8.5, 18.0), 'prop': (5.0, 12.5, 15.0), 'own': (9.0, 10.0, 11.0), 'letter': (11.0, 13.5, 16.0), 'pre2023': (9.0, 10.0, 15.0)},
    'values_per_caption': {'ml': (0.12, 0.74, 2.7), 'prop': (0.62, 1.64, 4.15), 'own': (0.71, 1.08, 1.45), 'letter': (0.71, 1.35, 2.0), 'pre2023': (0.71, 0.84, 1.45)},
    'captions_with_value': {'ml': (8.0, 36.85, 83.3), 'prop': (28.6, 55.85, 84.6), 'own': (42.9, 58.95, 75.0), 'letter': (42.9, 46.45, 50.0), 'pre2023': (42.9, 43.95, 75.0)},
    'median_sentence': {'ml': (21.0, 21.5, 24.0), 'prop': (21.0, 22.0, 25.0), 'own': (19.0, 19.5, 20.0), 'letter': (22.0, 22.5, 23.0), 'pre2023': (19.0, 20.5, 21.0)},
    'share_le12': {'ml': (7.2, 11.95, 16.3), 'prop': (8.5, 12.85, 16.5), 'own': (15.9, 17.65, 19.4), 'letter': (9.0, 9.3, 9.6), 'pre2023': (10.1, 14.25, 19.4)},
    'share_ge30': {'ml': (19.8, 23.4, 30.0), 'prop': (20.6, 28.9, 34.6), 'own': (11.9, 15.2, 18.5), 'letter': (23.0, 26.3, 29.6), 'pre2023': (11.9, 19.15, 28.7)},
    'share_ge40': {'ml': (4.0, 5.55, 8.9), 'prop': (5.5, 7.75, 16.6), 'own': (3.0, 3.85, 4.7), 'letter': (8.2, 9.65, 11.1), 'pre2023': (3.0, 4.35, 7.0)},
    'monotony': {'ml': (21.6, 22.6, 25.3), 'prop': (17.3, 20.65, 23.4), 'own': (26.9, 29.15, 31.4), 'letter': (20.5, 21.8, 23.1), 'pre2023': (21.6, 24.5, 31.4)},
    'sentences_per_paragraph': {'ml': (3.0, 3.5, 5.0), 'prop': (2.0, 3.0, 4.0), 'own': (3.0, 3.5, 4.0), 'letter': (6.0, 7.0, 8.0), 'pre2023': (3.0, 3.5, 4.0)},
    'pattern_1': {'ml': (0.2, 0.82, 1.44), 'prop': (0.0, 0.37, 1.77), 'own': (0.39, 0.56, 0.74), 'letter': (0.0, 0.17, 0.35), 'pre2023': (0.0, 0.3, 0.74)},
    'pattern_2': {'ml': (0.0, 0.0, 0.71), 'prop': (0.0, 0.0, 0.64), 'own': (0.2, 0.84, 1.48), 'letter': (0.0, 0.0, 0.0), 'pre2023': (0.0, 0.1, 1.48)},
    'pattern_3': {'ml': (0.0, 0.18, 1.03), 'prop': (0.0, 0.16, 1.38), 'own': (0.59, 1.41, 2.23), 'letter': (0.0, 0.14, 0.29), 'pre2023': (0.0, 0.4, 2.23)},
    'pattern_4': {'ml': (0.34, 0.47, 1.24), 'prop': (0.0, 0.57, 1.44), 'own': (0.79, 1.51, 2.23), 'letter': (1.39, 1.43, 1.47), 'pre2023': (0.3, 0.59, 2.23)},
    'pattern_5': {'ml': (0.79, 1.51, 3.29), 'prop': (0.98, 1.25, 1.92), 'own': (0.0, 0.69, 1.38), 'letter': (1.04, 1.11, 1.18), 'pre2023': (0.0, 0.99, 1.38)},
    'pattern_6': {'ml': (0.2, 0.76, 1.85), 'prop': (0.82, 1.36, 2.53), 'own': (0.74, 0.96, 1.18), 'letter': (1.18, 2.67, 4.16), 'pre2023': (0.2, 0.81, 1.18)},
    'pattern_7': {'ml': (0.0, 0.0, 0.24), 'prop': (0.0, 0.0, 0.15), 'own': (0.0, 0.0, 0.0), 'letter': (0.0, 0.0, 0.0), 'pre2023': (0.0, 0.07, 0.2)},
    'pattern_8': {'ml': (2.14, 4.51, 5.61), 'prop': (1.68, 2.24, 3.56), 'own': (3.71, 3.73, 3.74), 'letter': (4.12, 4.49, 4.86), 'pre2023': (3.37, 3.63, 3.74)},
    'pattern_9': {'ml': (0.53, 8.65, 13.11), 'prop': (6.95, 13.12, 18.18), 'own': (1.48, 6.35, 11.21), 'letter': (2.35, 2.39, 2.43), 'pre2023': (1.48, 8.29, 16.04)},
    'pattern_10': {'ml': (0.0, 0.0, 0.0), 'prop': (0.0, 0.0, 0.39), 'own': (0.0, 0.0, 0.0), 'letter': (0.0, 0.0, 0.0), 'pre2023': (0.0, 0.0, 0.0)},
    'pattern_11': {'ml': (0.4, 1.02, 1.85), 'prop': (0.0, 0.96, 2.88), 'own': (2.23, 4.07, 5.9), 'letter': (2.43, 4.89, 7.35), 'pre2023': (0.79, 1.56, 5.9)},
    'pattern_12': {'ml': (0.82, 1.34, 1.59), 'prop': (0.41, 2.33, 4.73), 'own': (0.0, 0.49, 0.98), 'letter': (0.59, 0.81, 1.04), 'pre2023': (0.0, 1.29, 2.82)},
    'pattern_13': {'ml': (0.0, 0.44, 1.39), 'prop': (0.0, 0.15, 1.54), 'own': (0.0, 0.1, 0.2), 'letter': (0.88, 0.96, 1.04), 'pre2023': (0.0, 0.17, 1.39)},
    'pattern_14': {'ml': (0.6, 1.38, 2.0), 'prop': (0.0, 1.48, 2.36), 'own': (0.0, 0.1, 0.2), 'letter': (0.29, 0.32, 0.35), 'pre2023': (0.0, 0.4, 0.74)},
}
PATTERN_SHORT = {1: 'antithesis frames', 2: 'dashes as punctuation', 3: 'colon followed by a clause',
                 4: 'signpost at sentence start', 5: 'hype vocabulary', 6: 'participial tail',
                 7: '"First, ... Second, ..." sequences', 8: '"This/These" openers',
                 9: 'first person (we / our / us)', 10: 'questions', 11: 'parenthetical asides',
                 12: 'semicolons', 13: '"respectively"', 14: 'turn openers (However, But, ...)'}
BAND_DECIMALS = {'max_in_paragraph': 0, 'values_per_caption': 2}      # others: B and C 1, D 2
BAND_ROWS = [
    ('values_per_1000_main', 'B  quoted values per 1000 words, main text',
     lambda r: (r['B']['parts'].get('main') or {}).get('per_1000_words')),
    ('par_share_0', 'B  paragraphs with no quoted value, %', lambda r: r['B']['paragraph_shares_percent']['0']),
    ('par_share_1_2', 'B  paragraphs with 1-2 values, %', lambda r: r['B']['paragraph_shares_percent']['1-2']),
    ('par_share_3_5', 'B  paragraphs with 3-5 values, %', lambda r: r['B']['paragraph_shares_percent']['3-5']),
    ('par_share_6plus', 'B  paragraphs with 6 or more values, %', lambda r: r['B']['paragraph_shares_percent']['6+']),
    ('max_in_paragraph', 'B  most values in one paragraph', lambda r: r['B']['max_values_in_a_paragraph']),
    ('values_per_caption', 'B  quoted values per caption, mean', lambda r: r['B']['captions']['values_per_caption']),
    ('captions_with_value', 'B  captions with a quoted value, %', lambda r: r['B']['captions']['share_with_a_value']),
    ('median_sentence', 'C  words per sentence, median', lambda r: r['C']['median_words']),
    ('share_le12', 'C  sentences of at most 12 words, %', lambda r: r['C']['share_le12']),
    ('share_ge30', 'C  sentences of at least 30 words, %', lambda r: r['C']['share_ge30']),
    ('share_ge40', 'C  sentences of at least 40 words, %', lambda r: r['C']['share_ge40']),
    ('monotony', 'C  monotony index, %', lambda r: r['C']['monotony_index']),
    ('sentences_per_paragraph', 'C  sentences per paragraph, median', lambda r: r['C']['median_sentences_per_paragraph']),
] + [('pattern_%d' % k, 'D%-2d %s /1000 w' % (k, PATTERN_SHORT[k]),
      (lambda k: lambda r: r['D']['patterns'][str(k)]['per_1000_words'])(k)) for k in range(1, 15)]
RANGE_NOTE = ('A corpus range is not a target: it says where sixteen of the seventeen corpus papers lie '
              '(A_SCOUT is in no group), and no text should be changed only to move a number.')


def shuffle_test(res, n=300, seed=1):
    """The monotony index of the draft beside the same index after its sentences were shuffled n
    times inside the paragraph sizes, the test that the corpus papers were put to."""
    pars = [p['lengths'] for p in res['C']['per_paragraph'] if p['lengths']]
    flat, sizes = [x for L in pars for x in L], [len(L) for L in pars]

    def mono(pp):
        d = c = 0
        for L in pp:
            for a, b in zip(L, L[1:]):
                d += 1
                c += abs(a - b) <= 3
        return 100.0 * c / d if d else None
    real = mono(pars)
    if real is None:
        return None
    rng, vals = random.Random(seed), []
    for _ in range(n):
        rng.shuffle(flat)
        out, i = [], 0
        for s in sizes:
            out.append(flat[i:i + s])
            i += s
        vals.append(mono(out))
    m = sum(vals) / len(vals)
    sd = (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5
    return {'shuffles': n, 'draft': round(real, 1), 'shuffled_mean': round(m, 1), 'shuffled_sd': round(sd, 1),
            'shuffled_min': round(min(vals), 1), 'shuffled_max': round(max(vals), 1)}


def summary(res, profile):
    first = PROFILES[profile]
    order = [g for g in BAND_GROUPS if g[0] == first] + [g for g in BAND_GROUPS if g[0] != first]
    rows = []
    for key, label, fn in BAND_ROWS:
        try:
            v = fn(res)
        except (KeyError, TypeError):
            v = None
        rows.append({'key': key, 'measure': label, 'draft': v,
                     'decimals': BAND_DECIMALS.get(key, 2 if key.startswith('pattern') else 1),
                     'corpus_range': {g[0]: {'min': CORPUS_BANDS[key][g[0]][0], 'median': CORPUS_BANDS[key][g[0]][1],
                                             'max': CORPUS_BANDS[key][g[0]][2]} for g in order}})
    return {'profile': profile, 'note': RANGE_NOTE,
            'groups': [{'key': g[0], 'name': g[1], 'short': g[2], 'papers': g[3].split()} for g in order],
            'rows': rows, 'shuffle': shuffle_test(res)}


def _num(v, nd):
    return '-' if v is None else ('%.' + str(nd) + 'f') % v


def summary_text(S, counts):
    L = []
    add = L.append
    add('The draft beside corpus ranges: smallest to largest value over the papers of a group, median in')
    add('parentheses. A corpus range is not a target: it says where sixteen of the seventeen corpus papers')
    add('lie (A_SCOUT is in no group), and no text should be changed only to move a number.')
    for g in S['groups']:
        add('  %-17s %s (%d): %s' % (g['short'], g['name'], len(g['papers']), ' '.join(g['papers'])))
    add('')
    head = '%-46s %7s' % ('measure', 'draft')
    for g in S['groups']:
        head += '  %-19s' % g['short']
    add(head)
    for r in S['rows']:
        nd = r['decimals']
        line = '%-46s %7s' % (clip(r['measure'], 46), _num(r['draft'], nd))
        for g in S['groups']:
            b = r['corpus_range'][g['key']]
            line += '  %-19s' % ('%s-%s (%s)' % (_num(b['min'], nd), _num(b['max'], nd), _num(b['median'], nd)))
        add(line.rstrip())
    sh = S.get('shuffle')
    if sh:
        add('')
        add('Monotony index of this draft %.1f%%; with its sentences shuffled %d times inside the paragraph sizes:'
            % (sh['draft'], sh['shuffles']))
        add('mean %.1f%% (standard deviation %.1f), from %.1f to %.1f. In the corpus papers the real index lies at or'
            % (sh['shuffled_mean'], sh['shuffled_sd'], sh['shuffled_min'], sh['shuffled_max']))
        add('above the shuffled mean, or less than one standard deviation below it (README.md).')
    add('')
    add('Passages listed for a second look in this draft (a flag is a question, not an error; the corpus')
    add('papers raise the same flags):')
    for label, n in counts:
        add('  %-74s %4d' % (label, n))
    return L


# ----------------------------------------------------------------------------------------
# sentences, captions, tokens
# ----------------------------------------------------------------------------------------
def scope_paras(doc, scope):
    u = doc.units
    return [p for p in doc.paras if not u[p['unit']]['dropped'] and (scope == 'all' or u[p['unit']]['part'] == 'main')]


def sec_label(doc, p):
    u = doc.units[p['unit']]
    return ((u['num'] + ' ') if u['num'] else '') + u['title']


def top_unit(doc, i):
    """The index of the level-1 section that unit i belongs to."""
    u = doc.units[i]
    return u['parent'] if u['level'] == 2 and u['parent'] is not None else i


def where(x):
    return '%s:%d' % (x['file'], x['line'])


def first_words(t, k=10):
    w = t.split()
    return ' '.join(w[:k]) + (' …' if len(w) > k else '')


def caption_records(doc, pu):
    """Captions as sentences, read in the same way as the running text."""
    out = []
    for c in doc.captions:
        t = tidy(c['raw'].replace(PARA, ' ').replace(ITEM, ' ').replace(CITE, ''))
        sents = []
        for o, st in split_sentences(t):
            wv = word_view(st)
            nv = num_view(st)
            sents.append({'file': c['file'], 'line': c['line'], 'wv': wv, 'num': nv, 'n': count_words(wv),
                          'values': find_values(nv, pu)[0], 'caption': True})
        wv = word_view(t)
        out.append({'kind': c['kind'], 'file': c['file'], 'line': c['line'], 'wv': wv, 'num': num_view(t),
                    'words': count_words(wv), 'sents': sents, 'values': find_values(num_view(t), pu)[0]})
    return out


def core_of(tok):
    return tok.strip(EDGE)


DET_WORDS = set("""the a an this these those its their our his her each every any some no both all such
another other either neither whose""".split())
PREP_WORDS = set("""of in on at for with by from as to than into onto over under between among through
across about above below per via without within after before during against along around toward
towards upon until beyond near behind inside outside up down off out versus""".split())
STOP_WORDS = set("""and or but nor not is are was were be been being has have had do does did can cannot
could may might will would shall should must that which who whom what where when while if then so
there here it we they them us he she i also only very thus hence yet still however therefore
although though because since whether""".split())
FRAME_BAD_END = set('''and or but nor that which who whose where when while if because although though since
is are was were be been being has have had do does did can cannot could may might will would shall should
must not also only'''.split())
# plural nouns that are also verb forms: they do not make a word sequence a clause
NOUNY = set('''sets results limits means works leads turns causes increases needs holds helps offers yields
shows uses starts falls rises moves passes stands stops scales shifts spans tries wins decays scatters couples
probes measures tracks hits cuts runs fits tests plots points samples models labels values gains changes steps
forms places ranges shares'''.split())
FRAME_BAD_START = set('and or but nor'.split())
NOT_PART = {'need', 'indeed', 'speed', 'seed', 'feed', 'bed', 'red', 'shed', 'hundred', 'embed', 'proceed',
            'exceed', 'succeed', 'breed', 'weed', 'deed', 'greed', 'naked', 'wicked', 'sacred', 'kindred',
            'infrared', 'bleed', 'reed', 'creed', 'steed', 'heed'}
PARTICIPLE_IRREG = set('''shown given known done made seen taken found chosen driven drawn written set put built
held left kept brought thought sought bound broken spent sent lost met paid said told understood undertaken
overcome begun grown thrown proven hidden laid led fed split spread struck worn born borne frozen
forgotten fallen risen withheld upheld dealt meant won cut run read'''.split())
FINITE_FORMS = (VERB_3SG | (THIS_VERBS - AUX)) - NOUNY
NUM_TOKEN_RE = re.compile(r'[(\[+\-−±∓~≈<>≤≥=]*[0-9][0-9.,]*[%‰]?[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]*[)\]%]*')


def find_names(sent_list):
    """Words that are capitalised inside sentences more often than not: names (Gaussian, Lorentz)."""
    cap, low = Counter(), Counter()
    for s in sent_list:
        for raw in s['wv'].split()[1:]:
            c = core_of(raw)
            if re.fullmatch(r"[A-Z][a-z]+(?:'s|’s)?", c):
                cap.add(re.sub(r"['’]s$", '', c))
            elif re.fullmatch(r'[a-z]+', c):
                low.add(c)
    return {w for w, n in cap.items() if n > low.get(w.lower(), 0)}


def frame_tokens(wv, names):
    """-> [(token, kind)] with None where punctuation breaks the sequence.  Kinds: P placeholder,
    D determiner, R preposition, S other function word, N name, C content word."""
    out = []
    for raw in wv.split():
        if raw in ('—', '–', '-', '/', '|'):
            out.append(None)
            continue
        lead = len(raw) - len(raw.lstrip(EDGE))
        c = raw.strip(EDGE)
        trail = raw[lead + len(c):]
        if any(ch in '([{' for ch in raw[:lead]):
            out.append(None)
        if c:
            c = re.sub(r"['’]s$", '', c)
            if c in PLACEHOLDERS:
                out.append((c, 'P'))
            elif c.startswith(UNK) or not re.search(r'[A-Za-z]', c):
                out.append(('NUM' if NUM_TOKEN_RE.fullmatch(c) else 'SYM', 'P'))
            elif NUM_TOKEN_RE.fullmatch(c):
                out.append(('NUM', 'P'))
            elif c in names or sum(ch.isupper() for ch in c) >= 2 or re.search(r'[a-z][A-Z]|[0-9]', c):
                out.append((c, 'N'))
            else:
                lw = c.lower()
                out.append((lw, 'D' if lw in DET_WORDS else 'R' if lw in PREP_WORDS else
                            'S' if lw in STOP_WORDS else 'C'))
        if any(ch in ',;:)]}' for ch in trail) or any(ch in ')]}' for ch in raw[:lead]):
            out.append(None)
    return out


def is_participle(w):
    return (w.endswith('ed') and len(w) >= 5 and w not in NOT_PART) or w in PARTICIPLE_IRREG


def frame_ok(toks, count=10 ** 6):
    """True if the word sequence is a way of putting things and not just a term or a name."""
    words = [w for w, _ in toks]
    kinds = [k for _, k in toks]
    if kinds[0] == 'P' or kinds[-1] == 'P':
        return False
    content = [i for i, k in enumerate(kinds) if k in 'NC']
    if len(content) < 2:                             # function words, or one word with them
        return False
    if kinds[-1] == 'D' or words[-1] in FRAME_BAD_END or words[0] in FRAME_BAD_START:
        return False
    if all(kinds[i] == 'N' for i in content):        # a name: Monte Carlo (MATH), Standard Model
        return False
    if ' '.join(words) in FIXED_FRAME_NAMES:         # counted in the fixed list
        return False
    finite = any(words[i] in FINITE_FORMS for i in content)

    def noun_phrase(lo, hi, joins=('of', 'and', 'or')):
        """[the] signal region; signal and background; the parameter of interest: a term."""
        need, i = True, lo                           # need: a noun must come next
        while i < hi:
            if kinds[i] in 'NCP':
                need = False
            elif kinds[i] == 'D' and need is not False or (kinds[i] == 'D' and i == lo):
                need = True
            elif words[i] in joins and not need:
                need = True
                if i + 1 < hi and kinds[i + 1] == 'D':
                    i += 1
            else:
                return False
            i += 1
        return not need
    n = len(kinds)
    if not finite:
        if noun_phrase(0, n):
            return False
        if kinds[-1] == 'R' and noun_phrase(0, n - 1):           # "true edges of"
            return False
        if kinds[0] == 'R' and noun_phrase(1, n, ('and', 'or')) and count < 6:
            return False                             # one prepositional phrase: listed from six uses on
    if kinds[-1] in 'RS' and len(toks) > 3 and frame_ok(toks[:-1]):
        return False                                 # the shorter sequence is listed
    return True


# Stock phrases: two defining formulas and five phrases that the older checkers flagged.  Each
# occurs in the corpus papers (references/voice.md), so the count describes and does not judge.
FIXED_FRAMES = [
    ('referred to as', r'\breferred to as\b'), ('is defined as', r'\b(?:is|are) defined as\b'),
    ('in order to', r'\bin order to\b'), ('it is worth', r'\bit is worth\b'),
    ('note that', r'\bnote that\b'), ('as follows', r'\bas follows\b'), ('the fact that', r'\bthe fact that\b'),
]
FIXED_FRAMES = [(k, re.compile(p, re.I)) for k, p in FIXED_FRAMES]
FIXED_FRAME_NAMES = {k for k, _ in FIXED_FRAMES}
# Phrases that narrate how the analysis was run and recorded.  A sentence that holds one may state
# something that bears on the validity of a result; such a statement stays, once, where it applies.
BOOKKEEPING = [
    ('we recorded', r'\bwe record(?:ed)?\b'),
    ('fixed in advance / fixed before', r'\bfixed (?:in advance|before(?:hand)?)\b'),
    ('unless stated otherwise', r'\bunless (?:stated|noted|specified|indicated) otherwise\b|'
                                r'\bunless otherwise (?:stated|noted|specified|indicated)\b'),
    ('by construction', r'\bby construction\b'), ('as written', r'\bas written\b'),
    ('the written rules', r'\bthe written rules?\b'),
]
BOOKKEEPING = [(k, re.compile(p, re.I)) for k, p in BOOKKEEPING]
# Multiples and fractions given in words: a comparison made in words instead of numerals.
_NUMW = r'(?:one|two|three|four|five|six|seven|eight|nine|ten|[0-9]+(?:\.[0-9]+)?)'
RATIO_WORDS_RE = re.compile(
    r'\b(?:twice|thrice|half(?!-)|halves|' + _NUMW + r'\s+times|(?:two|three|four|five|ten|hundred)fold|'
    r'(?:one|two|three)[ -](?:third|quarter|fourth|fifth|sixth|seventh|eighth|ninth|tenth)s?|'
    r'a (?:third|quarter|fourth|fifth|sixth|seventh|eighth|ninth|tenth) of)\b', re.I)


def is_list(t):
    """A colon, a semicolon, two enumerators such as (a) (b), or three short items in a row."""
    if re.search(r':(?!\d)|;', t) or len(re.findall(r'\((?:[a-z]|[ivx]{1,4}|\d)\)', t)) >= 2:
        return True
    run = 0
    for part in t.split(',')[1:]:
        run = run + 1 if 0 < len(part.split()) <= 5 else 0
        if run >= 3:
            return True
    return False


# ----------------------------------------------------------------------------------------
# E. passages to reread
# ----------------------------------------------------------------------------------------
def repeated_frames(sents, min_count=4):
    """Word sequences of three to six words that occur at least min_count times."""
    names = find_names(sents)
    occ = {}
    for si, s in enumerate(sents):
        toks = frame_tokens(s['wv'], names)
        n = len(toks)
        for i in range(n):
            if toks[i] is None:
                continue
            if i + 1 >= n or toks[i + 1] is None:
                continue
            for k in range(3, 7):
                if i + k > n or toks[i + k - 1] is None:
                    break
                occ.setdefault(tuple(toks[i:i + k]), []).append((si, i))
    cands = [(g, o) for g, o in occ.items() if len(o) >= min_count and frame_ok(g, len(o))]
    cands.sort(key=lambda x: (-len(x[0]), -len(x[1]), x[1][0]))
    kept, cover = [], {}
    for g, o in cands:
        k = len(g)
        hit = 0
        for si, i in o:
            for i2, k2 in cover.get(si, ()):
                if min(i + k, i2 + k2) - max(i, i2) >= 2:
                    hit += 1
                    break
        if hit >= 0.75 * len(o):
            continue                                 # the same words, already listed with a longer frame
        kept.append((g, o))
        for si, i in o:
            cover.setdefault(si, []).append((i, k))
    kept.sort(key=lambda x: (-len(x[1]), -len(x[0]), x[1][0]))
    return [{'frame': ' '.join(w for w, _ in g), 'words': len(g), 'count': len(o),
             'at': [where(sents[si]) for si, _ in o[:3]]} for g, o in kept]


def dup_tokens(wv):
    out = []
    for raw in wv.split():
        c = core_of(raw)
        if not c or not WORDCH.search(c):
            continue
        out.append(c if c in PLACEHOLDERS else c.lower())
    return out


def repeated_sequences(items, nmin=8):
    """Sequences of nmin or more words that occur twice or more.  items: sentence records with
    'wv', 'file', 'line' and, for captions, 'caption'."""
    toks = [dup_tokens(s['wv']) for s in items]
    index = {}
    for si, tk in enumerate(toks):
        for i in range(len(tk) - nmin + 1):
            index.setdefault(tuple(tk[i:i + nmin]), []).append((si, i))
    found, order = {}, []
    for si, tk in enumerate(toks):
        i = 0
        while i <= len(tk) - nmin:
            s0, i0 = index[tuple(tk[i:i + nmin])][0]
            if (s0, i0) == (si, i) or (s0 == si and i0 + nmin > i):
                i += 1
                continue
            t0, n = toks[s0], nmin
            while i + n < len(tk) and i0 + n < len(t0) and tk[i + n] == t0[i0 + n] and not (s0 == si and i0 + n >= i):
                n += 1
            seq = tuple(tk[i:i + n])
            if sum(1 for w in seq if w not in PLACEHOLDERS and re.search(r'[a-z]', w)) >= 6:
                if seq not in found:
                    found[seq] = [(s0, i0)]
                    order.append(seq)
                if (si, i) not in found[seq]:
                    found[seq].append((si, i))
            i += n - nmin + 1
    def inside(a, b):
        return any(b[k:k + len(a)] == a for k in range(len(b) - len(a) + 1))
    kept = []
    for seq in sorted(order, key=lambda q: -len(q)):
        host = next((h for h in kept if len(h) > len(seq) and inside(seq, h)), None)
        if host is None:
            kept.append(seq)
            continue
        have = {si for si, _ in found[host]}
        found.setdefault(('part', host), []).extend(x for x in found[seq] if x[0] not in have)
    out = []

    def show(si):
        return where(items[si]) + (' (caption)' if items[si].get('caption') else '')
    for seq in kept:
        locs = found[seq]
        part = []
        for si, _ in found.get(('part', seq), []):
            if show(si) not in part:
                part.append(show(si))
        out.append({'words': len(seq), 'text': ' '.join(seq), 'count': len(locs),
                    'at': [show(si) for si, _ in locs], 'part_of_it_also_at': part,
                    'captions_only': all(items[si].get('caption') for si, _ in locs)})
    out.sort(key=lambda r: (r['captions_only'], -r['words']))
    return out


def opener_word(wv):
    t = re.sub(r'^[“"‘\'(\[]+', '', wv).split()
    w = core_of(t[0]) if t else ''
    return w if w and w not in PLACEHOLDERS and re.fullmatch(r"[A-Za-z][A-Za-z'’\-]*", w) else ''


def section_e(doc, scope, caps):
    paras = scope_paras(doc, scope)
    units = doc.units
    sents = [s for p in paras for s in p['sents']]
    E = {}
    # a. number-list paragraphs: the test of references/results-and-figures.md
    a, a2 = [], []
    for p in paras:
        n = len(p['values'])
        na = sum(1 for c, _ in p['values'] if c == 'a')
        why = []
        if n >= 6:
            why.append('%d quoted values' % n)
        if p['words'] >= 40 and 100.0 * n / p['words'] > 5:
            why.append('%.1f values per 100 words' % (100.0 * n / p['words']))
        if na >= 2:
            why.append('%d values with an uncertainty' % na)
        ratios = [m.group(0) for s in p['sents'] for m in RATIO_WORDS_RE.finditer(s['num'])]
        rec = {'file': p['file'], 'line': p['line'], 'section': sec_label(doc, p), 'values': n,
               'words': p['words'], 'first_words': first_words(p['sents'][0]['num']),
               'list': ['%s:%s' % (c, t) for c, t in p['values']], 'in_words': ratios}
        if why:
            a.append(dict(rec, why='; '.join(why)))
        if len(ratios) >= 3:
            a2.append(dict(rec, why='%d multiples or fractions in words' % len(ratios)))
    E['a'] = a
    E['a_words'] = a2
    # b. runs of short and of long sentences inside one paragraph
    b = []
    for p in paras:
        for kind, test in (('short', lambda x: x <= 14), ('long', lambda x: x >= 30)):
            run = []
            for s in p['sents'] + [None]:
                if s is not None and test(s['n']):
                    run.append(s)
                    continue
                if len(run) >= 3:
                    b.append({'kind': kind, 'file': run[0]['file'], 'line': run[0]['line'],
                              'last_line': run[-1]['line'], 'section': sec_label(doc, p),
                              'lengths': [x['n'] for x in run], 'first_words': first_words(run[0]['num'])})
                run = []
    E['b'] = b
    # c. repeated frames
    E['c'] = {'frames': repeated_frames(sents), 'fixed': []}
    for name, rx in FIXED_FRAMES:
        hits = [s for s in sents for _ in rx.finditer(s['wv'])]
        E['c']['fixed'].append({'frame': name, 'count': len(hits), 'at': [where(s) for s in hits[:3]]})
    # d. long sequences that occur twice (running text and captions)
    cap_sents = [s for c in caps for s in c['sents']]
    E['d'] = repeated_sequences(sents + cap_sents)
    # e. consecutive sentences with the same first word
    e = []
    for p in paras:
        run, word = [], None
        for s in p['sents'] + [None]:
            w = opener_word(s['wv']) if s is not None else None
            if w and w == word:
                run.append(s)
                continue
            if len(run) >= 3:
                e.append({'word': word, 'count': len(run), 'file': run[0]['file'], 'line': run[0]['line'],
                          'last_line': run[-1]['line'], 'section': sec_label(doc, p),
                          'first_words': first_words(run[0]['num'], 8)})
            run, word = ([s], w) if w else ([], None)
    E['e'] = e
    # f. very long sentences
    E['f'] = [{'file': s['file'], 'line': s['line'], 'words': s['n'], 'list_like': is_list(s['wv']),
               'first_words': first_words(s['num'], 12)} for s in sents if s['n'] >= 45]
    # g. bookkeeping register
    g, per = [], {}
    for p in paras:
        t = top_unit(doc, p['unit'])
        for s in p['sents']:
            hits = [k for k, rx in BOOKKEEPING if rx.search(s['wv'])]
            for key in sorted({t, p['unit']}):
                c = per.setdefault(key, [0, 0])
                c[0] += 1
                c[1] += bool(hits)
            if hits:
                g.append({'file': s['file'], 'line': s['line'], 'what': ', '.join(hits),
                          'section': sec_label(doc, p), 'text': clip(s['wv'], 130)})
    rows = []
    for i, u in enumerate(units):
        if i not in per:
            continue
        n, k = per[i]
        rows.append({'num': u['num'], 'title': u['title'], 'level': u['level'], 'sentences': n,
                     'bookkeeping': k, 'share_percent': pct(k, n)})
    tot = len(sents)
    E['g'] = {'sentences': g, 'sections': rows, 'share_percent': pct(len(g), tot),
              'words_counted': dict(sorted(Counter_of(h for x in g for h in x['what'].split(', ')).items(),
                                           key=lambda kv: (-kv[1], kv[0])))}
    return E


def Counter_of(it):
    c = Counter()
    for x in it:
        c.add(x)
    return c


# ----------------------------------------------------------------------------------------
# inventory of the source: labels, references, citation keys, formulas, floats, tables
# ----------------------------------------------------------------------------------------
TAB_ENVS = r'tabular\*?|tabularx|tabulary|longtable\*?|supertabular\*?|xtabular\*?|tabu|NiceTabular\*?|scotch'
TAB_NARGS = {'tabular': 1, 'tabular*': 2, 'tabularx': 2, 'tabulary': 2, 'longtable': 1, 'longtable*': 1,
             'supertabular': 1, 'supertabular*': 2, 'xtabular': 1, 'xtabular*': 2, 'tabu': 1,
             'NiceTabular': 1, 'NiceTabular*': 2, 'scotch': 1}
INV_CITE_RE = re.compile(r'\\(' + '|'.join(sorted(CITE_CMDS | TEXTCITE_CMDS, key=len, reverse=True))
                         + r')(?![A-Za-z@])\*?\s*(?:\[[^\]]*\]\s*){0,2}\{([^{}]*)\}')
INV_REF_RE = re.compile(r'\\(' + '|'.join(sorted(REF_CMDS - {'hyperref'}, key=len, reverse=True))
                        + r')(?![A-Za-z@])\*?\s*(?:\[[^\]]*\]\s*)?\{([^{}]*)\}(?:\s*\{([^{}]*)\})?')
INV_HREF_RE = re.compile(r'\\hyperref\s*\[([^\]]*)\]')
INV_LABEL_RE = re.compile(r'\\label\s*\{([^{}]*)\}')
INV_CAPTION_RE = re.compile(r'\\(?:top|fig|table|bottom)?caption(?:of\s*\{[^{}]*\})?(?![A-Za-z@])\*?')
INV_MATH_RE = re.compile(r'\\begin\s*\{(' + MATH_ENVS + r')\}|\\\[|\\\(|\$\$|\$|\\ensuremath\s*\{|\\.', re.S)
TAB_RULE_RE = re.compile(r'\\(?:hline|toprule|midrule|bottomrule|colrule|botrule|endfirsthead|endhead|endfoot|'
                         r'endlastfoot|centering|small|footnotesize|scriptsize|noindent)(?![A-Za-z@])|'
                         r'\\(?:cline|cmidrule|specialrule|addlinespace|noalign|rowcolor|arrayrulecolor)'
                         r'(?:\s*\([^)]*\))?(?:\s*\[[^\]]*\])?(?:\s*\{[^{}]*\})*|\\(?:label|caption)\s*\{[^{}]*\}')


def norm_formula(c, display=False):
    c = re.sub(r'\\(?:label|tag)\s*\{[^{}]*\}|\\(?:nonumber|notag)(?![A-Za-z])', ' ', c)
    c = c.replace(SOFT, ' ').replace(GONE, ' ').replace(PARA, ' ')
    c = re.sub(r'\s+', ' ', c).strip()
    if display:
        c = re.sub(r'(?:\\[,;:!]|\\q?quad(?![A-Za-z])|\\\\|~|\s|[.,;])+$', '', c)
    return re.sub(r'(?<![A-Za-z0-9]) | (?![A-Za-z0-9])', '', c)


def clean_piece(t):
    """A piece of LaTeX as the plain text in which numbers are looked for."""
    try:
        return num_view(tidy(conv_text(display_math(t), Counter()).replace(CITE, '')))
    except Exception:                                # never fail on a table cell
        return tidy(re.sub(r'\\[A-Za-z@]+|[{}$]', ' ', t))


class Inventory(object):
    def __init__(self, doc):
        self.labels, self.refs, self.cites, self.formulas = [], [], [], []
        self.floats, self.tables, self.heads = [], [], []
        self.cited_names = set()
        self.order = {}                              # (file, line) -> position in reading order
        base = 0
        for s, src in doc.sources:
            for g, (f, n) in enumerate(src.map):
                self.order.setdefault((src.files[f], n), base + g)
            self._scan(s, src, base)
            base += len(src.map) + 1

    def _scan(self, s, src, base):
        starts = [m.start() for m in re.finditer(r'\n|\v', s)]

        def gl(pos):
            return 1 + bisect.bisect_left(starts, pos)

        def at(pos):
            f, n = src.loc(gl(pos))
            return {'file': f, 'line': n, 'order': base + gl(pos) - 1 + pos * 1e-9}
        m = re.search(r'\\begin\s*\{thebibliography\}', s)
        end = m.start() if m else len(s)

        def spans(envs):
            out = []
            for m in re.finditer(r'\\begin\s*\{(' + envs + r')\}', s[:end]):
                e = re.compile(r'\\end\s*\{' + re.escape(m.group(1)) + r'\}').search(s, m.end())
                if e:
                    out.append((m.start(), e.end(), m.group(1), m.end(), e.start()))
            return out
        fl_spans = spans(FLOAT_ENVS)
        tb_spans = spans(TAB_ENVS)
        sub_spans = spans(r'subfigure\*?|subtable\*?|subcaptionblock')
        k_app = None
        for m in re.finditer(r'\\appendix(?![A-Za-z@])|\\begin\s*\{appendi(?:x|ces)\}', s[:end]):
            k_app = m.start()
            break

        def inside(pos, sp):
            for x in sp:
                if x[0] <= pos < x[1]:
                    return x
            return None
        # headings
        head_spans = []
        for m in HEAD_RE.finditer(s[:end]):
            j = m.end()
            if s[j:j + 1] == '*':
                j += 1
            o, j2 = read_optional(s, skip_ws(s, j))
            j = skip_ws(s, j2 if o is not None else j)
            if j < len(s) and s[j] == '{':
                g, j3 = read_group(s, j)
                if g is not None:
                    name = m.group(0)[1:]
                    h = dict(at(m.start()), cmd=name, raw=g, start=m.start(), end=j3,
                             appendix=k_app is not None and m.start() > k_app, key=None)
                    head_spans.append(h)
                    self.heads.append(h)
        # floats
        cap_spans = []
        for a, b, env, ia, ib in fl_spans:
            if inside(a, [x for x in fl_spans if x[0] < a]):
                continue                             # a float nested in turnpage or the like
            kind = 'table' if 'tab' in env else 'algorithm' if 'algorithm' in env or 'listing' in env else 'figure'
            if env == 'turnpage':
                kind = 'table' if '\\begin{table' in s[ia:ib] or '\\begin{tabular' in s[ia:ib] else 'figure'
            caps = []
            for cm in INV_CAPTION_RE.finditer(s, ia, ib):
                if inside(cm.start(), sub_spans):
                    continue
                o, j = read_optional(s, skip_ws(s, cm.end()))
                j = skip_ws(s, j)
                if j < len(s) and s[j] == '{':
                    g, j2 = read_group(s, j)
                    if g is not None:
                        caps.append((cm.start(), j2))
                        cap_spans.append((cm.start(), j2))
            keys, early = [], []
            for lm in INV_LABEL_RE.finditer(s, ia, ib):
                key = lm.group(1).strip()
                keys.append(key)
                if caps and lm.start() < caps[0][0] and not inside(lm.start(), sub_spans):
                    early.append(key)
            self.floats.append(dict(at(a), kind=kind, keys=keys, captions=len(caps), early_labels=early,
                                    appendix=k_app is not None and a > k_app, span=(base, a, b)))
        # labels
        math_sp = self._math(s, end, at, tb_spans, cap_spans, inside)
        for lm in INV_LABEL_RE.finditer(s[:end]):
            pos, key = lm.start(), lm.group(1).strip()
            f = inside(pos, fl_spans)
            kind = 'other'
            if f:
                kind = 'tab' if 'tab' in f[2] else 'alg' if 'algorithm' in f[2] or 'listing' in f[2] else 'fig'
            elif inside(pos, math_sp):
                kind = 'eq'
            else:
                prev = [h for h in head_spans if h['start'] <= pos]
                if prev:
                    h = prev[-1]
                    gap = s[h['end']:pos] if pos >= h['end'] else ''
                    if not re.sub(r'[\s\x1f\x1e]|\\label\s*\{[^{}]*\}', '', gap):
                        kind = 'app' if h['appendix'] else 'sec'
                        if h['key'] is None:
                            h['key'] = key
            self.labels.append(dict(at(pos), key=key, kind=kind))

        def ctx(pos):
            if inside(pos, cap_spans):
                return 'caption'
            if inside(pos, tb_spans):
                return 'table'
            if inside(pos, fl_spans):
                return 'float'
            return 'text'
        for m in INV_REF_RE.finditer(s[:end]):
            keys = [k.strip() for k in m.group(2).split(',') if k.strip()]
            if m.group(1) in ('crefrange', 'Crefrange') and m.group(3):
                keys += [k.strip() for k in m.group(3).split(',') if k.strip()]
            self.refs.append(dict(at(m.start()), keys=keys, cmd=m.group(1), ctx=ctx(m.start())))
        for m in INV_HREF_RE.finditer(s[:end]):
            self.refs.append(dict(at(m.start()), keys=[m.group(1).strip()], cmd='hyperref', ctx=ctx(m.start())))
        for m in INV_CITE_RE.finditer(s[:end]):
            for k in m.group(2).split(','):
                k = k.strip()
                if k and k != '*':
                    self.cites.append(dict(at(m.start()), key=k, ctx=ctx(m.start())))
            before = re.sub(r'\\[A-Za-z@]+|[{}~$]', ' ', s[max(0, m.start() - 60):m.start()]).split()[-4:]
            for w in before:
                for part in re.split(r'[-/]', core_of(w)):
                    if sum(c.isupper() for c in part) >= 2:
                        self.cited_names.add(acr_norm(part))
        # tables
        for a, b, env, ia, ib in tb_spans:
            if inside(a, [x for x in tb_spans if x[0] < a]):
                continue
            j = ia
            o, j2 = read_optional(s, skip_ws(s, j))
            if o is not None:
                j = j2
            for _ in range(TAB_NARGS.get(env, 1)):
                j2 = skip_ws(s, j)
                if j2 < ib and s[j2] == '{':
                    g, j3 = read_group(s, j2)
                    if g is not None:
                        j = j3
            fl = [f for f in self.floats if f['span'][0] == base and f['span'][1] <= a < f['span'][2]]
            key = fl[0]['keys'][0] if fl and fl[0]['keys'] else None
            self.tables.append(dict(at(a), key=key, rows=self._rows(s[j:ib]), body=s[j:ib]))

    def _math(self, s, end, at, tb_spans, cap_spans, inside):
        """Record every formula; return the spans of the displayed ones."""
        disp, pos = [], 0

        def add(kind, a, b, content):
            c = norm_formula(content, kind == 'display')
            if c:
                where_ = 'caption' if inside(a, cap_spans) else 'table' if inside(a, tb_spans) else 'text'
                self.formulas.append(dict(at(a), kind=kind, text=c, ctx=where_))
            if kind == 'display':
                disp.append((a, b))
        while True:
            m = INV_MATH_RE.search(s, pos, end)
            if not m:
                break
            t, a = m.group(0), m.start()
            if m.group(1):
                e = re.compile(r'\\end\s*\{' + re.escape(m.group(1)) + r'\}').search(s, m.end())
                if not e:
                    pos = m.end()
                    continue
                add('display', a, e.end(), s[m.end():e.start()])
                pos = e.end()
            elif t == '\\[' or t == '\\(':
                k = s.find('\\]' if t == '\\[' else '\\)', m.end())
                if k < 0:
                    pos = m.end()
                    continue
                add('display' if t == '\\[' else 'inline', a, k + 2, s[m.end():k])
                pos = k + 2
            elif t == '$$':
                k = m.end()
                while True:
                    k = s.find('$$', k)
                    if k < 0 or s[k - 1] != '\\':
                        break
                    k += 2
                if k < 0:
                    pos = m.end()
                    continue
                add('display', a, k + 2, s[m.end():k])
                pos = k + 2
            elif t == '$':
                k = find_dollar(s, a)
                if k < 0:
                    pos = m.end()
                    continue
                add('inline', a, k + 1, s[a + 1:k])
                pos = k + 1
            elif t.startswith('\\ensuremath'):
                g, k = read_group(s, m.end() - 1)
                if g is None:
                    pos = m.end()
                    continue
                add('inline', a, k, g)
                pos = k
            else:
                pos = m.end()
        return disp

    @staticmethod
    def _rows(body):
        body = TAB_RULE_RE.sub(' ', body)
        body = replace_command(body, 'multicolumn|multirow', 3, lambda nm, a, o, st: ' ' + a[2] + ' ')
        rows = []
        for r in re.split(r'\\\\(?:\s*\[[^\]]*\])?|\\(?:tabularnewline|cr)(?![A-Za-z@])', body):
            cells = [clean_piece(c.replace('\\&', '\ue040')).replace('\ue040', '&')
                     for c in re.split(r'(?<!\\)&', r)]
            if any(c for c in cells):
                rows.append(cells)
        return rows


# ----------------------------------------------------------------------------------------
# H. checks ported from style_check.py (hep-writing-skill) and andre_style_check.py
# ----------------------------------------------------------------------------------------
KNOWN_ACR = set('''LHC HL-LHC LEP LEP2 ILC CLIC FCC FCC-ee FCC-hh FCC-eh CEPC SPPC ATLAS CMS LHCB ALICE FASER
FASER2 FPF SND SND@LHC MATHUSLA CODEX ANUBIS MOEDAL TOTEM SHIP NA62 NA64 KOTO KEK BES BESIII CERN SLAC FNAL
BNL DESY PSI TRIUMF RHIC EIC HERA SPS DUNE NOVA T2K KATRIN LZ XENON XENONNT PANDAX CDMS CRESST DAMA ADMX CAST
IAXO AMS LIGO CMB BBN WMAP SM BSM QCD QED EW CP CPT CKM PMNS NLO NNLO N3LO LO LL NLL NNLL N3LL PDF MC ML NN
CL CLS GEV TEV MEV KEV EV PEV 1D 2D 3D 4D 5D GPU CPU TPU RAM UV IR RMS US USA UK EU DOE NSF ERC NASA STFC DFG
PYTHIA PYTHIA8 HERWIG SHERPA POWHEG GEANT GEANT4 DELPHES MADGRAPH MG5 ROOT HEPDATA RIVET FASTJET MCFM NNPDF
CTEQ MSTW LHAPDF TMVA CUDA API JSON CSV URL HTML PHD ID OK FAQ AI LLM CPU GPUS IEEE APS JHEP PRD PRL EPJC
ARXIV MB GB TB PB HZ MHZ GHZ KHZ PDFS NNS'''.upper().split())
ACR_TOKEN_RE = re.compile(r'(?<![A-Za-z0-9\u0370-\u03ff\\\u2c6e@])([A-Z][A-Za-z0-9@&]*(?:-[A-Z0-9][A-Za-z0-9@&]*)*)'
                          r'(?![A-Za-z0-9\u0370-\u03ff])')
DEF_PAREN_RE = re.compile(r'((?:[A-Za-z][\w\'’-]*\s+){0,8}[A-Za-z][\w\'’-]*)\s*\(\s*([A-Z][A-Za-z0-9@&-]*[A-Z0-9][a-z0-9]?s?)'
                          r'\s*-?\s*(?:[;,][^)]*)?\)')
DEF_REV_RE = re.compile(r'\b([A-Z][A-Za-z0-9@&-]*[A-Z0-9])s?\s*\(\s*([A-Za-z][^()]{4,80})\)')
DEF_PHRASE_RE = re.compile(r'(?:[Rr]eferred to as|[Hh]ereafter|[Hh]enceforth|called|denoted(?: as| by)?|'
                           r'abbreviated(?: as)?|or simply)\s+(?:the\s+)?[“\x22]?([A-Z][A-Za-z0-9-]*[A-Z0-9])|'
                           r'\b([A-Z][A-Za-z0-9-]*[A-Z0-9])s?\s+(?:stands for|is short for)\b')


def acr_norm(tok):
    t = tok
    if len(t) >= 3 and t.endswith('s') and t[:-1].upper() == t[:-1]:
        t = t[:-1]
    return t


def is_acronym(t):
    if len(t) < 2 or sum(c.isupper() for c in t) < 2:
        return False
    if re.search(r'[a-z]', t) and not re.fullmatch(r'[A-Z0-9@&-]*[0-9][a-z]', t):
        return False
    if re.fullmatch(r'[IVX]+', t) or re.fullmatch(r'[WZH]{2,4}', t) or re.fullmatch(r'[XYZ]{2,3}', t):
        return False
    if re.search(r'\d[A-Z]', t) or re.fullmatch(r'[A-Z]{2}\d+', t) or re.fullmatch(r'[A-Z]+\d{2,}', t):
        return False          # identifiers and versions (CTEQ6L1, MSTW2008LO, KS0, IM12, DHSTB002)
    if re.fullmatch(r'[A-Z]{7,}', t):
        return False
    return True


def initials_ok(acr, words):
    letters = [c for c in acr if c.isalpha()]
    if not letters:
        return False
    first = letters[0].lower()
    for w in words[-(len(letters) + 3):]:
        for part in re.split(r'[-/]', w):
            if part[:1].lower() == first:
                return True
    return False


def find_definitions(plain):
    defs = []
    for m in DEF_PAREN_RE.finditer(plain):
        acr = acr_norm(m.group(2).rstrip('-'))
        words = m.group(1).split()
        if is_acronym(acr) and words and initials_ok(acr, words) and words[-1] != acr:
            defs.append(acr)
    for m in DEF_REV_RE.finditer(plain):
        acr = acr_norm(m.group(1))
        inner = m.group(2).split()
        if is_acronym(acr) and len(inner) >= 2 and any(w[:1].lower() == acr[0].lower() for w in inner[:3]):
            defs.append(acr)
    for m in DEF_PHRASE_RE.finditer(plain):
        acr = acr_norm(m.group(1) or m.group(2))
        if is_acronym(acr):
            defs.append(acr)
    return [a for a in defs if a not in PLACEHOLDERS]


def find_acronyms(plain, known):
    out = []
    for m in ACR_TOKEN_RE.finditer(plain):
        tok = m.group(1)
        if re.match(r'\s*\(\s*\d', plain[m.end():m.end() + 4]):
            continue                                  # SU(3), U(1) and the like
        whole = acr_norm(tok)
        if whole in PLACEHOLDERS:
            continue
        if re.match(r'\.[0-9]', plain[m.end():m.end() + 2]) or re.search(r'-[0-9]+(?:-|$)', tok):
            continue                                  # a version or a type number: NNPDF3.0, EJ-500
        if whole.upper() in known:
            out.append(whole)
            continue
        if re.sub(r'[0-9]+$', '', whole).upper() in known:
            out.append(re.sub(r'[0-9]+$', '', whole))
            continue
        for p in (tok.split('-') if '-' in tok else [tok]):
            p = acr_norm(p)
            if is_acronym(p) and p not in PLACEHOLDERS:
                out.append(p)
    return out


def all_sentences(doc, caps, inv):
    """Every sentence of the text and the captions in reading order, with part and kind."""
    out = []
    for p in doc.paras:
        u = doc.units[p['unit']]
        if u['dropped']:
            continue
        for k, s in enumerate(p['sents']):
            out.append({'s': s, 'part': u['part'], 'kind': 'prose', 'para': p, 'k': k,
                        'pos': (inv.order.get((s['file'], s['line']), 10 ** 9), 0, len(out))})
    for c in caps:
        for s in c['sents']:
            out.append({'s': s, 'part': 'caption', 'kind': 'caption', 'para': None, 'k': 0,
                        'pos': (inv.order.get((s['file'], s['line']), 10 ** 9), 1, len(out))})
    out.sort(key=lambda x: x['pos'])
    return out


def check_acronyms(sents, inv, known_extra):
    known = KNOWN_ACR | {k.upper() for k in known_extra}
    flags, notes = [], []
    defs, uses = {}, {}
    for x in sents:
        scope = 'abstract' if x['part'] == 'abstract' else 'body'
        t = x['s']['wv']
        for a in set(find_definitions(t)):
            defs.setdefault(a, {'abstract': [], 'body': []})[scope].append(x)
        for a in find_acronyms(t, known):
            uses.setdefault(a, []).append(x)

    def add(lst, x, msg, acr):
        lst.append({'file': x['s']['file'], 'line': x['s']['line'], 'acronym': acr, 'why': msg,
                    'text': clip(x['s']['wv'], 110)})
    for a, us in sorted(uses.items(), key=lambda kv: (kv[1][0]['pos'], kv[0])):
        d = defs.get(a, {'abstract': [], 'body': []})
        isknown = a.upper() in known
        if isknown and not d['body'] and not d['abstract']:
            continue
        abs_uses = [x for x in us if x['part'] == 'abstract']
        body_uses = [x for x in us if x['part'] != 'abstract']
        main_uses = [x for x in body_uses if x['kind'] != 'caption']
        if body_uses:
            if d['body']:
                first_def = min(d['body'], key=lambda x: x['pos'])
                early = [x for x in main_uses if x['pos'] < first_def['pos']]
                if early:
                    add(flags, early[0], '%s is used before its definition at %s' % (a, where(first_def['s'])), a)
                if len(d['body']) > 1:
                    add(notes, d['body'][1], '%s is defined %d times' % (a, len(d['body'])), a)
                if not isknown and not any(x not in d['body'] for x in body_uses):
                    add(notes, first_def, '%s is defined but not used again' % a, a)
            elif not isknown and a not in inv.cited_names:
                first = (main_uses or body_uses)[0]
                if d['abstract']:
                    add(flags, first, '%s is defined only in the abstract (%d use%s in the text)'
                        % (a, len(body_uses), '' if len(body_uses) == 1 else 's'), a)
                else:
                    add(flags, first, '%s is never defined (%d use%s)' % (a, len(us), '' if len(us) == 1 else 's'), a)
        if abs_uses and not isknown and not d['abstract']:
            add(flags, abs_uses[0], '%s is used in the abstract without a definition there' % a, a)
    return {'acronyms': len(uses), 'flags': flags, 'notes': notes,
            'all': {a: len(us) for a, us in sorted(uses.items())}}


FLOAT_W = r'(?:Figures?|Figs?\.?|Tables?|Tabs?\.?)'
REF_LIST = r'REF(?:\s*\(?[a-z]\)?)?(?:(?:,|\s+and|\s*–|\s+to)\s*REF(?:\s*\(?[a-z]\)?)?)*'
HAND_VERBS = (r'shows?|presents?|displays?|depicts?|illustrates?|gives?|contains?|summari[sz]es?|lists?|reports?|'
              r'compares?|plots?|collects?|provides?')
HAND_PART = (r'shown|listed|given|summari[sz]ed|presented|displayed|plotted|reported|collected|compared|'
             r'illustrated|provided|depicted|tabulated')
HAND_SUBJ_RE = re.compile(r'^(?:The\s+)?' + FLOAT_W + r'\s+' + REF_LIST + r'\s+(?:also\s+|then\s+)?(?:' + HAND_VERBS + r')\b')
HAND_PASS_RE = re.compile(r'\b(?:is|are)\s+(?:also\s+|then\s+)?(?:' + HAND_PART + r')\s+in\s+'
                          r'(?:the\s+[\w-]+\s+(?:[\w-]+\s+)?panels?\s+of\s+)?' + FLOAT_W + r'\s+' + REF_LIST + r'\s*\.?$')
HAND_GENERIC_RE = re.compile(r'\b(?:the|our|these|all)\s+(?:main\s+|final\s+|obtained\s+|corresponding\s+)?'
                             r'(?:results?|distributions?|plots?|comparisons?|performance|outcomes?|histograms?|'
                             r'outputs?|numbers|values|details)\b', re.I)


def check_floats(doc, inv, sents):
    flags, notes = [], []

    def add(lst, x, why, text=''):
        lst.append({'file': x['file'], 'line': x['line'], 'why': why, 'text': text})
    labels = {}
    for l in inv.labels:
        if l['key'] in labels:
            add(flags, l, '\\label{%s} is defined twice (first at %s)' % (l['key'], where(labels[l['key']])))
        else:
            labels[l['key']] = l
    used = {k for r in inv.refs for k in r['keys']}
    missing_inputs = bool(doc.missing)
    seen = set()
    for r in inv.refs:
        for k in r['keys']:
            if k not in labels and k not in seen and r['cmd'] != 'pageref':
                seen.add(k)
                add(flags, r, '\\%s{%s} has no \\label in the files read%s' % (
                    r['cmd'], k, ' (some input files were not found)' if missing_inputs else ''))
    any_labels = any(f['keys'] for f in inv.floats)
    num = {'figure': 0, 'table': 0, 'algorithm': 0}
    name = {'figure': 'Fig.', 'table': 'Table', 'algorithm': 'Algorithm'}
    numbered = []
    for f in inv.floats:
        if not f['captions']:
            continue
        num[f['kind']] += 1
        f['num'] = num[f['kind']]
        numbered.append(f)
        tag = '%s %d' % (name[f['kind']], f['num'])
        for k in f['early_labels']:
            add(flags, f, '%s: \\label{%s} stands before \\caption, so \\ref prints the section number' % (tag, k))
        if not f['keys']:
            if any_labels:
                add(flags, f, '%s has no \\label, so the text cannot refer to it' % tag)
        elif not any(k in used for k in f['keys']):
            add(flags, f, '%s (\\label{%s}) is never referenced in the text' % (tag, f['keys'][0]))
    # order of first citation, main text only
    for kind in ('figure', 'table'):
        first = {}
        for f in numbered:
            if f['kind'] != kind or f['appendix']:
                continue
            rs = [r for r in inv.refs if r['ctx'] == 'text' and any(k in f['keys'] for k in r['keys'])]
            if rs:
                first[f['num']] = min(rs, key=lambda r: r['order'])
        seq = sorted(first.items(), key=lambda kv: kv[1]['order'])
        for i, (n, r) in enumerate(seq):
            later = [(m, rr) for m, rr in seq[i + 1:] if m < n]
            if later:
                m, rr = min(later, key=lambda x: x[0])
                add(flags, r, '%s %d is first cited here, before %s %d (first cited at %s)' % (
                    name[kind], n, name[kind], m, where(rr)))
    # appendices
    apps = [h for h in inv.heads if h['appendix'] and h['cmd'] in ('section', 'chapter') and not BACK_MATTER_RE.match(
        tidy(re.sub(r'\\label\s*\{[^{}]*\}|\\[A-Za-z]+|[{}]', ' ', h['raw'])))]
    main_text = ' '.join(s['wv'] for p in doc.paras if doc.units[p['unit']]['part'] == 'main'
                         and not doc.units[p['unit']]['dropped'] for s in p['sents'])
    for h in apps:
        if h['key'] is None:
            if len(apps) == 1 and re.search(r'\b[Aa]ppendix\b', main_text):
                continue
            add(notes, h, 'appendix "%s" has no \\label' % clip(tidy(re.sub(r'\\[A-Za-z]+|[{}]', ' ', h['raw'])), 40))
        elif h['key'] not in used and not (len(apps) == 1 and re.search(r'\b[Aa]ppendix\b', main_text)):
            add(flags, h, 'appendix \\label{%s} is never referenced in the text' % h['key'])
    eq = [l for l in inv.labels if l['kind'] == 'eq']
    eq_un = [l for l in eq if l['key'] not in used]
    if eq_un:
        add(notes, eq_un[0], '%d of %d equation labels are never referenced (%s)' % (
            len(eq_un), len(eq), ', '.join(l['key'] for l in eq_un[:5])))
    # hand-offs: a sentence that only points to a float and closes its paragraph
    hand = []
    for x in sents:
        if x['kind'] != 'prose':
            continue
        s, p = x['s'], x['para']
        t = s['wv']
        if 'REF' not in t or s['values'] or s['n'] > 22:
            continue
        if not (HAND_SUBJ_RE.search(t) or HAND_PASS_RE.search(t)):
            continue
        if x['k'] != len(p['sents']) - 1:
            continue                                 # a sentence follows in the same paragraph
        generic = bool(HAND_GENERIC_RE.search(t)) and s['n'] <= 10
        hand.append({'file': s['file'], 'line': s['line'], 'text': clip(t, 110),
                     'why': ('names the float and "%s" only; ' % HAND_GENERIC_RE.search(t).group(0) if generic else '')
                     + 'closes its paragraph: no sentence after it says what to see'})
    flags.sort(key=lambda f: (inv.order.get((f['file'], f['line']), 0)))
    return {'floats': len(inv.floats), 'numbered': dict(num), 'labels': len(inv.labels),
            'references': sum(len(r['keys']) for r in inv.refs), 'flags': flags, 'notes': notes, 'handoffs': hand}


SURE_VERBS = re.compile(r"\b(is|are|was|were|has|have|had|shows?|displays?|illustrates?|compares?|presents?|"
                        r"represents?|corresponds?|denotes?|indicates?|depicts?|summarizes?|consists?|includes?|"
                        r"contains?|agrees?)\b")
FRONTED = ['In', 'For', 'To', 'At', 'After', 'Before', 'Since', 'While', 'Because', 'As', 'When', 'If',
           'With', 'From', 'By', 'Using', 'Although', 'Given', 'Under', 'Following', 'Due']


def caption_opening(t):
    """-> article, panel, other or bare (a noun phrase without article; a symbol counts)."""
    t = re.sub(r'^\([^()]{1,30}\)\s*', '', t)
    tk = re.sub(r'^[“"‘\'(\[]+', '', t).split()
    w1 = core_of(tk[0]) if tk else ''
    if w1 in ('The', 'A', 'An'):
        return 'article'
    if w1 in ('Left', 'Right', 'Top', 'Bottom', 'Upper', 'Lower', 'Center', 'Middle'):
        return 'panel'
    if w1 in FRONTED or w1 in ('Same', 'Here', 'This', 'These', 'Each', 'All', 'We', 'Shown',
                               'On', 'Within', 'During', 'Over', 'Among'):
        return 'other'
    return 'bare'


def check_captions(caps, long_words=100):
    rows, flags = [], []
    cls = Counter()
    for c in caps:
        op = caption_opening(c['wv'])
        cls.add(op)
        first = c['sents'][0]['wv'] if c['sents'] else c['wv']
        verb = SURE_VERBS.search(first)
        why = []
        if op == 'article':
            why.append('opens with an article')
        elif op != 'bare':
            why.append('does not open with what is shown (%s)' % ('a panel word' if op == 'panel' else 'other opening'))
        if verb:
            why.append('first sentence is a full sentence ("%s")' % verb.group(0))
        if c['words'] > long_words:
            why.append('%d words' % c['words'])
        if re.search(r'\b[Ww]e\b', c['wv']):
            why.append('has "we"')
        rows.append({'kind': c['kind'], 'file': c['file'], 'line': c['line'], 'words': c['words'],
                     'sentences': len(c['sents']), 'opening': op, 'values': len(c['values'])})
        if why:
            flags.append({'file': c['file'], 'line': c['line'], 'why': '; '.join(why),
                          'text': first_words(c['wv'], 12)})
    return {'captions': len(caps), 'opening': dict(sorted(cls.items())),
            'share_bare_percent': pct(cls.get('bare', 0), len(caps)),
            'median_words': median([c['words'] for c in caps]),
            'max_words': max([c['words'] for c in caps]) if caps else None,
            'median_sentences': median([len(c['sents']) for c in caps]),
            'first_sentence_without_sure_verb_percent': pct(sum(1 for c in caps if not SURE_VERBS.search(
                c['sents'][0]['wv'] if c['sents'] else c['wv'])), len(caps)),
            'flags': flags, 'all': rows}


BE = {'is', 'are', 'was', 'were', 'be', 'been', 'being'}
PASS_ADV = {'not', 'also', 'then', 'only', 'still', 'often', 'further', 'thus', 'therefore', 'well', 'now',
            'already', 'always', 'never', 'first', 'again', 'here', 'instead', 'all', 'both', 'each',
            'subsequently', 'thereby', 'usually', 'typically', 'generally', 'currently'}
IT_PASSIVE_RE = re.compile(r'\bit (?:is|was|has been|had been|can be|could be|will be|may be) (?:found|shown|'
                           r'observed|seen|demonstrated|concluded|determined|verified|confirmed|expected|believed|'
                           r'assumed|argued|known|estimated|suggested|proposed) that\b', re.I)
PLAIN_WORD_RE = re.compile('^[A-Za-z]+(?:[-\'’][A-Za-z]+)*$')


def passive_count(wv):
    """Forms of "be" followed, after at most two adverbs, by a participle (style_check.py, check 10)."""
    low = [core_of(t).lower() for t in wv.split()]
    n = 0
    for k, t in enumerate(low):
        if t not in BE:
            continue
        j, skipped = k + 1, 0
        while j < len(low) and skipped < 2 and (low[j] in PASS_ADV or (low[j].endswith('ly') and len(low[j]) > 3)):
            j += 1
            skipped += 1
        if j < len(low):
            w = low[j]
            if (w.endswith('ed') and len(w) >= 4 and w not in NOT_PART and PLAIN_WORD_RE.match(w)) or w in PARTICIPLE_IRREG:
                n += 1
    return n


def check_voice(doc, sents):
    rows = []
    for name, test in (('abstract', lambda x: x['part'] == 'abstract'), ('main text', lambda x: x['part'] == 'main'),
                       ('appendix', lambda x: x['part'] == 'appendix'), ('captions', lambda x: x['kind'] == 'caption')):
        ss = [x for x in sents if test(x)]
        if ss:
            k = sum(1 for x in ss if passive_count(x['s']['wv']))
            rows.append({'part': name, 'sentences': len(ss), 'with_passive': k, 'share_percent': pct(k, len(ss))})
    it = [{'file': x['s']['file'], 'line': x['s']['line'], 'why': '"%s"' % m.group(0), 'text': clip(x['s']['wv'], 110)}
          for x in sents for m in IT_PASSIVE_RE.finditer(x['s']['wv'])]
    body = [p for p in doc.paras if p['kind'] == 'body' and not doc.units[p['unit']]['dropped']
            and doc.units[p['unit']]['part'] != 'abstract']
    n8 = sum(1 for p in body if len(p['sents']) >= 8)
    return {'passive': rows, 'it_is_found_that': it,
            'paragraphs': {'paragraphs': len(body), 'of_8_or_more_sentences_percent': pct(n8, len(body)),
                           'longest_sentences': max([len(p['sents']) for p in body]) if body else None,
                           'longest_words': max([p['words'] for p in body]) if body else None}}


WORDTOK_RE = re.compile('[A-Za-z][A-Za-z\'’]*(?:-[A-Za-z][A-Za-z\'’]*)*')
TERM_FW = set('''a an the of to in on for with by from at as and or but nor not no is are was were be been
being has have had do does did can could may might will would shall should must this that these those
which who whom whose what where when while if than then there here it its we our us they their them
such each both all any some many more most less other another into onto over under between among
through across about above below per via without within also only so very'''.split())
PARTICLES = {'up', 'off', 'on', 'out', 'down', 'in', 'over', 'back', 'away', 'through', 'about'}
SPELL_FAMILIES = [
    ('-or/-our', re.compile(r'\b(flavo|colo|behavio|favo|hono|labo|neighbo|humo|vapo|rigo|vigo|odo|tumo|armo|'
                            r'endeavo|harbo|rumo|savio|valo|splendo|parlo)(u?)r(s|ed|ing|ful|less|al|ally|ite|ites|'
                            r'able|ably|ings)?\b', re.I), lambda m: 'UK' if m.group(2) else 'US'),
    ('-ize/-ise', re.compile(r'\b(real|normal|renormal|optim|minim|maxim|character|util|organ|recogn|emphas|summar|'
                             r'general|local|regular|parametr|parameter|standard|visual|final|initial|special|'
                             r'categor|author|central|neutral|polar|random|symmetr|quant|linear|discret|digit|'
                             r'synchron|stabil|ideal|hypothes|memor|critic|theor|trivial|vector|token|mobil|homogen|'
                             r'harmon|magnet|crystall|marginal|factor|diagonal|orthogonal|unitar|legal|item|priorit|'
                             r'capital|conceptual|formal|individual|modular|sanit|apolog|familiar|immun|material|'
                             r'modern|natural|minimal|maximal|optimal|global|personal|summar|tensor|matrix)'
                             r'i([sz])(e|es|ed|ing|ation|ations|er|ers|able)\b', re.I),
     lambda m: 'UK' if m.group(2).lower() == 's' else 'US'),
    ('-yze/-yse', re.compile(r'\b(?!analyses\b)(anal|paral|catal|hydrol|electrol|dial)y([sz])(e|es|ed|ing|er|ers)\b', re.I),
     lambda m: 'UK' if m.group(2).lower() == 's' else 'US'),
    ('-l/-ll', re.compile(r'\b(model|label|travel|cancel|signal|tunnel|channel|level|fuel|total|equal|dial|counsel|'
                          r'marshal|jewel)(l?)(ed|ing|er|ers)\b', re.I), lambda m: 'UK' if m.group(2) else 'US'),
    ('-er/-re', re.compile(r'\b(cent|fib|lit|theat|calib|sab|somb|spect)(er|re|r)(s|d|ed|ing)?\b(?!-?[a-z])', re.I),
     lambda m: 'UK' if m.group(2).lower() in ('re', 'r') else 'US'),
    ('other', re.compile(r'\b(catalog|analog|artifact|aluminum|defense|offense|skeptic|sulfur|judgment|'
                         r'acknowledgment|aging|fulfill|enroll|focused|focusing|percent)(s|al|ally)?\b|'
                         r'\b(catalogue|analogue|artefact|aluminium|defence|offence|sceptic|sulphur|judgement|'
                         r'acknowledgement|ageing|fulfil|enrol|focussed|focussing|per cent)(s|al|ally)?\b', re.I),
     lambda m: 'US' if m.group(1) else 'UK'),
]
PARAM_RE = re.compile(r'\bparamet(e?)ri[sz](?:e|es|ed|ing|ation|ations)\b', re.I)
TERM_MASK_RE = re.compile(r'\b(?:MATH|EQN|REF|CODE|URL)\b|' + UNK + r'[A-Za-z@]+')


def check_terms(sents):
    """Spelling variants of one term (style_check.py, check 8, without the comparison of hyphenated
    and open compounds, which depends on grammar)."""
    flags = []
    toks, by_sent = [], []
    for x in sents:
        p = TERM_MASK_RE.sub(' ; ', x['s']['wv'])
        ms = list(WORDTOK_RE.finditer(p))
        row = []
        for k, m in enumerate(ms):
            pre = p[:m.start()].rstrip()
            initial = (k == 0) or pre.endswith((':', '•', '.', '?', '!', '(', '“', '\x22', ';'))
            t = {'w': m.group(0), 'lw': m.group(0).lower(), 's': x['s'], 'initial': initial,
                 'next': (ms[k + 1].group(0).lower() if k + 1 < len(ms)
                          and not re.search(r'[.,;:()]', p[m.end():ms[k + 1].start()]) else None),
                 'after': p[m.end():m.end() + 4]}
            row.append(t)
            toks.append(t)
        by_sent.append(row)
    words = {}
    for t in toks:
        words.setdefault(t['lw'], []).append(t)

    def add(first, why):
        flags.append({'file': first['s']['file'], 'line': first['s']['line'], 'why': why})

    def lines(ts):
        ls = []
        for t in ts:
            w = where(t['s'])
            if w not in ls:
                ls.append(w)
        return ', '.join(ls[:4]) + (' …' if len(ls) > 4 else '')

    def describe(forms):
        forms = sorted(forms, key=lambda f: -len(f[1]))
        minor = [t for _, ts in forms[1:] for t in ts]
        add(minor[0], 'one term, %d spellings: %s (the rarer at %s)' % (
            len(forms), '; '.join('"%s" %d×' % (n, len(ts)) for n, ts in forms), lines(minor)))
    seen = set()
    # hyphenated against closed: pile-up / pileup
    for lw, ts in sorted(words.items()):
        if '-' not in lw or not re.fullmatch(r'[a-z]+(?:-[a-z]+)+', lw) or len(lw) < 5:
            continue
        parts = lw.split('-')
        if any(len(p) < 2 for p in parts):
            continue
        closed = ''.join(parts)
        if closed in words and len(closed) >= 5 and closed not in seen:
            seen.add(closed)
            describe([(ts[0]['w'], ts), (words[closed][0]['w'], words[closed])])
    # open against closed: data set / dataset
    pairs = {}
    for row in by_sent:
        for a, b in zip(row, row[1:]):
            if a['next'] == b['lw']:
                pairs.setdefault((a['lw'], b['lw']), []).append(a)
    for (w1, w2), ts in sorted(pairs.items()):
        closed = w1 + w2
        if (closed in seen or len(w1) < 3 or len(w2) < 3 or w1 in TERM_FW or w2 in TERM_FW or w2 in PARTICLES
                or closed not in words or w1 in ('out', 'over', 'under', 'every', 'any', 'some', 'no', 'can')):
            continue
        seen.add(closed)
        describe([('%s %s' % (w1, w2), ts), (words[closed][0]['w'], words[closed])])
    # capitals inside sentences: Gaussian / gaussian
    def shape(w):
        return 'upper' if w.isupper() else 'title' if w[0].isupper() and w[1:].islower() else \
            'lower' if w.islower() else 'mixed'
    caps = {}
    for row in by_sent:
        for k, t in enumerate(row):
            if t['initial'] or len(t['w']) < 4 or '-' in t['w']:
                continue
            sh = shape(t['w'])
            if sh == 'mixed':
                continue
            if sh == 'title':
                prev_cap = k > 0 and not row[k - 1]['initial'] and row[k - 1]['w'][0].isupper()
                next_cap = k + 1 < len(row) and row[k + 1]['w'][0].isupper() and t['next'] == row[k + 1]['lw']
                if prev_cap or next_cap or re.match(r'\s*(?:\d|[IVX]+\b|[A-H]\b|;|\()', t['after']):
                    continue
            if sh == 'upper' and (len(t['w']) <= 4 or t['w'] in KNOWN_ACR):
                continue
            caps.setdefault(t['lw'], {}).setdefault(sh, []).append(t)
    for lw, shapes in sorted(caps.items()):
        if len(shapes) < 2 or lw in ('figure', 'table', 'section', 'appendix', 'equation', 'figures', 'tables'):
            continue
        n_low = len(shapes.get('lower', []))
        n_cap = len(shapes.get('title', [])) + len(shapes.get('upper', []))
        if 'lower' in shapes and n_cap <= n_low:
            continue        # a usually-lower-case word: the capitals are sentence starts or titles
        forms = sorted(shapes.items(), key=lambda kv: -len(kv[1]))
        minor = [t for _, ts in forms[1:] for t in ts]
        add(minor[0], 'capitals vary inside sentences: %s (the rarer at %s)' % (
            '; '.join('"%s" %d×' % (ts[0]['w'], len(ts)) for _, ts in forms), lines(minor)))
    # American and British spelling
    fam = {}
    for x in sents:
        for name, rx, side in SPELL_FAMILIES:
            for m in rx.finditer(x['s']['wv']):
                fam.setdefault(name, {'US': [], 'UK': []})[side(m)].append({'w': m.group(0), 's': x['s']})
    us = sum(len(v['US']) for f, v in fam.items() if f != '-ize/-ise')
    uk = sum(len(v['UK']) for v in fam.values())
    dialect, other = ('US', 'UK') if us >= uk else ('UK', 'US')
    for name, v in sorted(fam.items()):
        minority = v[other]
        if dialect == 'UK' and name == '-ize/-ise':
            if not (v['US'] and v['UK']):
                continue
            minority = v['US'] if len(v['US']) < len(v['UK']) else v['UK']
        if not minority or (not v[dialect] and sum(len(x[dialect]) for x in fam.values()) == 0):
            continue
        wc = Counter_of(t['w'].lower() for t in minority)
        add(minority[0], '%s spelling %s in a text that otherwise uses %s spelling (at %s)' % (
            'British' if other == 'UK' else 'American',
            ', '.join('"%s" %d×' % (w, c) for w, c in sorted(wc.items(), key=lambda kv: (-kv[1], kv[0]))[:4]),
            'American' if dialect == 'US' else 'British', lines(minority)))
    pv = {}
    for x in sents:
        for m in PARAM_RE.finditer(x['s']['wv']):
            pv.setdefault('parameter-' if m.group(1) else 'parametr-', []).append({'w': m.group(0), 's': x['s']})
    if len(pv) == 2:
        forms = sorted(pv.items(), key=lambda kv: -len(kv[1]))
        add(forms[1][1][0], 'both "%s" (%d×) and "%s" (%d×) (the rarer at %s)' % (
            forms[0][1][0]['w'], len(forms[0][1]), forms[1][1][0]['w'], len(forms[1][1]), lines(forms[1][1])))
    return {'flags': flags}


def section_h(doc, inv, caps, known):
    sents = all_sentences(doc, caps, inv)
    return {'acronyms': check_acronyms(sents, inv, known), 'floats': check_floats(doc, inv, sents),
            'captions': check_captions(caps), 'terms': check_terms(sents), 'voice': check_voice(doc, sents)}


# ----------------------------------------------------------------------------------------
# F. headline numbers
# ----------------------------------------------------------------------------------------
ANYNUM_RE = re.compile(NUMCORE)
INTRO_RE = re.compile(r'^\W*(?:introduction|motivation|overview)\b', re.I)
CONCL_RE = re.compile(r'\b(?:conclusions?|summary|outlook|concluding|closing remarks|final remarks)\b', re.I)
UNIT_TAIL_RE = re.compile(r'([A-Za-zμµσΩ°Å][A-Za-zμµσΩ°/⁻¹²³.]*)\)?\s*$')


def plain_num(num):
    if re.fullmatch(r'[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?', num):
        num = num.replace(',', '')
    return '0' + num if num.startswith('.') else num


def parse_value(cls, text):
    """The numeral of a quoted value: {num, dec, unc, pct, unit, pow} or None."""
    m = ANYNUM_RE.search(text)
    if not m:
        return None
    num = plain_num(m.group(0))
    um = re.search(r'[±∓]\s?(' + NUMCORE + r')', text)
    pct_ = cls == 'b' or '%' in text or 'percent' in text
    pw = re.search(r'[×·]\s?10[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+', text)
    unit = ''
    if pct_:
        unit = '%'
    else:
        tm = UNIT_TAIL_RE.search(text)
        if tm and not re.fullmatch(_ULAB + r'\.?', tm.group(1), re.I):
            unit = tm.group(1)
    return {'num': num, 'dec': len(num.split('.')[1]) if '.' in num else 0,
            'unc': plain_num(um.group(1)) if um else None, 'pct': pct_, 'unit': unit,
            'pow': re.sub(r'\s', '', pw.group(0)) if pw else ''}


def rounds_to(coarse, fine):
    """True if the numeral fine, with the same or more decimals, is coarse at the rounding of coarse."""
    dc = len(coarse.split('.')[1]) if '.' in coarse else 0
    df = len(fine.split('.')[1]) if '.' in fine else 0
    if df < dc:
        return False
    try:
        a, b = decimal.Decimal(coarse), decimal.Decimal(fine)
    except decimal.InvalidOperation:
        return False
    if df == dc:
        return a == b
    return abs(a - b) * 2 <= decimal.Decimal(10) ** (-dc)


def compatible(a, b):
    if a['pow'] != b['pow']:
        return False
    if a['pct'] or b['pct']:
        return a['pct'] and b['pct']
    return a['unit'] == b['unit'] or not a['unit'] or not b['unit']


def table_numbers(inv):
    out = []
    for ti, t in enumerate(inv.tables):
        name = t['key'] or 'table %d' % (ti + 1)
        for ri, row in enumerate(t['rows']):
            for ci, cell in enumerate(row):
                for m in NUM_RE.finditer(cell):
                    if re.search(r'[±∓]\s?$', cell[:m.start()]):
                        continue                     # an uncertainty, not a value
                    out.append({'num': plain_num(m.group(0)), 'table': name, 'row': ri + 1, 'col': ci + 1,
                                'row_label': clip(row[0], 30) if ci else '', 'cell': clip(cell, 40),
                                'file': t['file'], 'line': t['line']})
    return out


def doc_values(doc, caps):
    """Every quoted value of the running text and the captions, parsed."""
    text, cap = [], []
    for p in doc.paras:
        if doc.units[p['unit']]['dropped']:
            continue
        for s in p['sents']:
            for cls, t in s['values']:
                v = parse_value(cls, t)
                if v:
                    text.append(dict(v, cls=cls, text=t, file=s['file'], line=s['line'], unit_index=p['unit'],
                                     section=sec_label(doc, p)))
    for c in caps:
        for cls, t in c['values']:
            v = parse_value(cls, t)
            if v:
                cap.append(dict(v, cls=cls, text=t, file=c['file'], line=c['line'], section='caption'))
    return text, cap


def section_f(doc, inv, caps):
    units = doc.units
    lvl1 = [i for i, u in enumerate(units) if u['level'] == 1 and not u['dropped'] and u['part'] == 'main'
            and not u['title'].startswith('(')]
    intro = next((i for i in lvl1 if INTRO_RE.search(units[i]['title'])), lvl1[0] if len(lvl1) > 1 else None)
    concl = [i for i in lvl1 if CONCL_RE.search(units[i]['title']) and i != intro]

    def role(i):
        if units[i]['part'] == 'abstract':
            return 'abstract'
        t = top_unit(doc, i)
        return 'introduction' if t == intro else 'conclusions' if t in concl else 'body'
    text, cap = doc_values(doc, caps)
    for v in text:
        v['role'] = role(v['unit_index'])
    body = [v for v in text if v['role'] == 'body']
    front = [v for v in text if v['role'] != 'body']
    tabs = table_numbers(inv)
    entries, index = [], {}
    for v in front:
        if v['cls'] not in 'ab':
            continue
        key = (v['num'], v['unit'], v['pow'])
        if key not in index:
            index[key] = {'value': v['text'], 'class': v['cls'], 'v': v, 'in': []}
            entries.append(index[key])
        index[key]['in'].append({'part': v['role'], 'file': v['file'], 'line': v['line']})
    for e in entries:
        h = e.pop('v')
        e['elsewhere'] = [{'where': 'text', 'value': o['text'], 'file': o['file'], 'line': o['line'],
                           'section': o['section']} for o in body
                          if compatible(h, o) and rounds_to(h['num'], o['num'])]
        e['elsewhere'] += [{'where': 'caption', 'value': o['text'], 'file': o['file'], 'line': o['line']}
                           for o in cap if compatible(h, o) and rounds_to(h['num'], o['num'])]
        seen = set()
        for o in tabs:
            if rounds_to(h['num'], o['num']) and (o['table'], o['row'], o['col']) not in seen:
                seen.add((o['table'], o['row'], o['col']))
                e['elsewhere'].append({'where': 'table', 'value': o['cell'], 'table': o['table'], 'row': o['row'],
                                       'row_label': o['row_label'], 'file': o['file'], 'line': o['line']})
        e['other_rounding_in_front_or_back'] = [
            {'value': o['text'], 'part': o['role'], 'file': o['file'], 'line': o['line'],
             'relation': 'finer' if rounds_to(h['num'], o['num']) else 'coarser'}
            for o in front if o['num'] != h['num'] and compatible(h, o)
            and (rounds_to(h['num'], o['num']) or rounds_to(o['num'], h['num']))]
        e['found_in_body_or_tables'] = bool(e['elsewhere'])
    return {'introduction': units[intro]['title'] if intro is not None else None,
            'conclusions': [units[i]['title'] for i in concl], 'has_abstract': any(u['part'] == 'abstract' for u in units),
            'values': entries, 'not_found': sum(1 for e in entries if not e['found_in_body_or_tables']),
            'tables_read': len(inv.tables)}


# ----------------------------------------------------------------------------------------
# G. --diff: the inventories of two versions
# ----------------------------------------------------------------------------------------
NUMBER_WORD = (r'one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|'
               r'hundred|thousand|half|twice|a|an|as|the same|MATH')
HEDGES = [
    ('may', r'\bmay\b(?!\s+(?:19|20)[0-9]{2}\b)'), ('might', r'\bmight\b'), ('could', r'\bcould\b'),
    ('can', r'\bcan\b(?!\s*not\b)'), ('cannot', r'\bcan\s*not\b'), ('would', r'\bwould\b'),
    ('should', r'\bshould\b'), ('suggests', r'\bsuggest(?:s|ed|ing)?\b'),
    ('indicates', r'\bindicat(?:e|es|ed|ing)\b'), ('appears', r'\bappear(?:s|ed)?\b'),
    ('seems', r'\bseem(?:s|ed)?\b'), ('likely', r'\b(?:un)?likely\b'), ('possibly', r'\bpossibl[ey]\b'),
    ('expected', r'\bexpect(?:ed|s)?\b'),
    ('attribute', r'\b(?:we|is|are|was|were|be|been)\s+(?:\w+\s+)?attribut(?:e|ed)\b'),
    ('we interpret', r'\bwe\s+(?:\w+\s+)?interpret\b'), ('consistent with', r'\bconsistent with\b'),
    ('within uncertainties', r'\bwithin (?:the |its |their )?(?:\w+ )?uncertaint(?:y|ies)\b'),
    ('not established', r'\bnot established\b'), ('does not establish', r'\b(?:does|do|did) not establish\b'),
    ('not resolved', r'\bnot resolved\b'), ('not', r"\bnot\b|n't\b"), ('no / never / none', r'\b(?:no|never|none)\b'),
    ('at most', r'\bat most\b'), ('at least', r'\bat least\b'), ('more than', r'\bmore than\b'),
    ('less than', r'\b(?:less|fewer) than\b'), ('roughly', r'\broughly\b'),
    ('about (before a quantity)', r'\babout\s+(?=[0-9(]|(?:' + NUMBER_WORD + r')\b)'),
    ('nearly', r'\bnearly\b'), ('approximately', r'\bapproximately\b'), ('mainly', r'\bmainly\b'),
    ('mostly', r'\bmostly\b'), ('largely', r'\blargely\b'), ('typically', r'\btypically\b'),
    ('significant(ly)', r'\bsignificant(?:ly)?\b'), ('measurably', r'\bmeasurabl[ey]\b'),
    ('although', r'\b(?:al)?though\b'), ('to our knowledge', r'\bto (?:the best of )?our knowledge\b'),
    ('to a good approximation', r'\bto a good approximation\b'),
]
HEDGES = [(k, re.compile(p, re.I)) for k, p in HEDGES]
UNC_PART_RE = re.compile(r'([±∓])\s?(' + NUMCORE + r')')
_ANUM = r'[+\-−]?\s?(?:' + NUMCORE + r')'
_ASP = r'(?:\\[,;:! ]|~|\s)*'
ASYM_TEX_RE = re.compile(
    r'(?<![0-9.])(' + NUMCORE + r')\)?' + _ASP + r'(?:\^\{?(' + _ANUM + r')(?:\\?%)?\}?' + _ASP + r'_\{?(' + _ANUM
    + r')(?:\\?%)?\}?|_\{?(' + _ANUM + r')(?:\\?%)?\}?' + _ASP + r'\^\{?(' + _ANUM + r')(?:\\?%)?\}?)')
VALUE_FORMULA_RE = re.compile(r'[0-9.,()\[\]+\-−±∓%×*/=<>~≈]*(?:[A-Za-zμµΩ°]{1,5}(?:[-−]?[0-9])?)?')
TAB_SPLIT_RE = re.compile(r'\\\\(?:\s*\[[^\]]*\])?|\\(?:tabularnewline|cr)(?![A-Za-z@])')
SPAN = '\ue041'        # a column covered by the \multicolumn to its left


def unit_keys(doc):
    """A key for each heading that survives an edit elsewhere: level, parent title, title and the
    number of earlier headings with the same three."""
    keys, seen = {}, Counter()
    for i, u in enumerate(doc.units):
        par = doc.units[u['parent']]['title'] if u['parent'] is not None else ''
        k = (u['level'], par, u['title'])
        seen.add(k)
        keys[i] = k + (seen[k],)
    return keys


def sign_of(text, written, start):
    """The sign written before the numeral that starts at or after offset start: '-', '+' or ''."""
    m = re.compile(r'(?<![0-9.,])' + re.escape(written) + r'(?![0-9])').search(text, start)
    if not m:
        return '', start
    j = m.start() - 1
    if j >= 0 and text[j] == ' ':
        j -= 1
    if j >= 0 and text[j] in '−-–+':
        prev = text[j - 1] if j >= 1 else ' '
        if not (prev.isalnum() or prev in ').%'):
            return ('+' if text[j] == '+' else '-'), m.end()
    return '', m.end()


def asym_text(m):
    if m.group(2) is not None:
        up, dn = m.group(2), m.group(3)
    else:
        dn, up = m.group(4), m.group(5)
    up, dn = re.sub(r'\s', '', up).replace('−', '-'), re.sub(r'\s', '', dn).replace('−', '-')
    up = up if up[:1] in '+-' else '+' + up
    dn = dn if dn[:1] in '+-' else '-' + dn
    return up[0] + plain_num(up[1:]) + '/' + dn[0] + plain_num(dn[1:])


def value_parts(cls, text):
    """A quoted value as one item: numeral, uncertainties, percent, power of ten, unit."""
    v = parse_value(cls, text)
    if not v:
        return None
    m = ANYNUM_RE.search(text)
    uncs = []
    cm = re.match(r'\s?\(([0-9]{1,3})\)', text[m.end():])
    if cm and '.' in m.group(0):
        uncs.append('(%s)' % cm.group(1))
    for um in UNC_PART_RE.finditer(text):
        uncs.append(um.group(1) + plain_num(um.group(2)))
    if '(+/−)' in text:
        uncs.append('+?/-?')                      # digits read from the source below
    v['uncs'], v['written'] = tuple(uncs), m.group(0)
    return v


def unit_ok(a, b):
    return a['unit'] == b['unit'] or not a['unit'] or not b['unit']


def sig_digits(num):
    return len(re.sub(r'^0+', '', num.replace('.', '').replace(',', '')))


def coarser_of(coarse, fine):
    """True if fine, written with more digits, rounds to coarse (41.27 to 41.3, 512384 to 512000)."""
    if coarse == fine:
        return False
    if rounds_to(coarse, fine):
        return True
    m = re.fullmatch(r'([0-9]+?)(0+)', coarse)
    if m and '.' not in fine and len(fine) == len(coarse) and fine.isdigit():
        return abs(int(coarse) - int(fine)) * 2 <= 10 ** len(m.group(2))
    return False


def unc_coarser(cu, fu):
    """The uncertainty strings cu (coarse) and fu (fine) agree after rounding."""
    if len(cu) != len(fu):
        return False
    for a, b in zip(cu, fu):
        if a == b:
            continue
        if a[:1] != b[:1] or not (a[1:].replace('.', '').isdigit() and b[1:].replace('.', '').isdigit()):
            return False
        if not coarser_of(a[1:], b[1:]):
            return False
    return True


def exact_print(o, c):
    """c prints the value o: the same numeral and, if o has one, the same uncertainty."""
    return c['snum'] == o['snum'] and (not o['uncs'] or c['uncs'] == o['uncs'])


def finer_print(o, c):
    return (sig_digits(o['num']) >= 2 and c['snum'][:1] == o['snum'][:1] and coarser_of(o['num'], c['num'])
            and (not o['uncs'] or unc_coarser(o['uncs'], c['uncs'])))


def is_value_formula(t):
    """An inline formula that holds only a quoted value ("12.43\\pm0.21", "4\\,\\mathrm{GeV}")."""
    t = re.sub(r'\\(?:mathrm|text|textrm|rm|mbox|unit|si|mathit)\s*\{([^{}]*)\}', r'\1', t)
    t = re.sub(r'\\(?:pm|mp|times|cdot|left|right|big|Big|quad|qquad|[,;:! %])', ' ', t)
    t = re.sub(r'[{}^_~\s]', '', t)
    return bool(re.search(r'[0-9]', t)) and VALUE_FORMULA_RE.fullmatch(t) is not None


def asym_formulas(inv):
    out = {}
    for f in inv.formulas:
        if f['kind'] == 'inline':
            for m in ASYM_TEX_RE.finditer(f['text']):
                out.setdefault(f['file'], []).append((f['line'], plain_num(m.group(1)), asym_text(m), f['ctx']))
    return out


def table_grid(body):
    """Rows of cells {clean, raw, cont}; a \\multicolumn spreads over the columns it spans."""
    body = TAB_RULE_RE.sub(' ', body)

    def span(nm, a, o, st):
        k = int(a[0].strip()) if a[0].strip().isdigit() else 1
        return a[2] + ('&' + SPAN) * (k - 1) if nm == 'multicolumn' and k > 1 else ' ' + a[2] + ' '
    body = replace_command(body, 'multicolumn|multirow', 3, span)
    grid = []
    for r in TAB_SPLIT_RE.split(body):
        row = []
        for c in re.split(r'(?<!\\)&', r):
            if c.strip() == SPAN:
                row.append({'clean': '', 'raw': '', 'cont': True})
            else:
                row.append({'clean': clean_piece(c.replace('\\&', '\ue040')).replace('\ue040', '&'),
                            'raw': c, 'cont': False})
        if any(x['clean'] for x in row):
            grid.append(row)
    return grid


def cell_items(cell, nxt):
    """The values of one table cell, each with its uncertainties (in the cell or in the next one)."""
    t, out = cell['clean'], []
    for m in NUM_RE.finditer(t):
        if re.search(r'[±∓]\s?$', t[:m.start()]):
            continue                                 # an uncertainty, not a value
        num, rest, uncs = plain_num(m.group(0)), t[m.end():], []
        cm = re.match(r'\s?\(([0-9]{1,3})\)', rest)
        if cm and '.' in m.group(0):
            uncs.append('(%s)' % cm.group(1))
            rest = rest[cm.end():]
        while True:
            um = re.match(r'\s?%?\s?(?:\(\w+\.?\)\s?)?([±∓])\s?(' + NUMCORE + r')', rest)
            if not um:
                break
            uncs.append(um.group(1) + plain_num(um.group(2)))
            rest = rest[um.end():]
        if rest.lstrip().startswith(ASYM):
            am = next((a for a in ASYM_TEX_RE.finditer(re.sub(r'\s+', '', cell['raw']))
                       if plain_num(a.group(1)) == num), None)
            uncs.append(asym_text(am) if am else '+?/-?')
        sign, _ = sign_of(t, m.group(0), m.start())
        out.append({'num': num, 'snum': ('-' if sign == '-' else '') + num, 'uncs': tuple(uncs)})
    if len(out) == 1 and not out[0]['uncs'] and nxt is not None:
        um = re.fullmatch(r'\s*([±∓])\s?(' + NUMCORE + r')\s*%?\s*', nxt['clean'])
        if um:
            out[0]['uncs'] = (um.group(1) + plain_num(um.group(2)),)
    return out


def table_items(inv):
    """Every value printed in a table, with the row label and the column header that name it."""
    out = []
    for ti, t in enumerate(inv.tables):
        name = t['key'] or 'table %d' % (ti + 1)
        grid = table_grid(t.get('body', ''))
        if not grid:
            continue

        def numeric(c):
            return bool(NUM_RE.search(c['clean']))
        first = next((k for k, r in enumerate(grid) if any(numeric(c) for c in (r[1:] if len(r) > 1 else r))),
                     len(grid))                      # the rows above the first row with a number are headers
        ncol = max(len(r) for r in grid)
        heads = []
        for c in range(ncol):
            parts = []
            for r in grid[:first]:
                k = min(c, len(r) - 1)
                while k > 0 and r[k]['cont']:
                    k -= 1
                if c < len(r) and r[k]['clean'] and r[k]['clean'] not in parts:
                    parts.append(r[k]['clean'])
            heads.append(' / '.join(parts))
        data = grid[first:]
        lead = [tuple(c['clean'] for c in r) for r in data]
        for ri, row in enumerate(data):
            for ci, cell in enumerate(row):
                found = cell_items(cell, row[ci + 1] if ci + 1 < len(row) else None)
                if not found:
                    continue
                label = ''
                for k in range(1, ci + 1):
                    label = ' | '.join(x for x in lead[ri][:k] if x)
                    if sum(1 for r in lead if r[:k] == lead[ri][:k]) == 1:
                        break
                else:
                    if ci and sum(1 for r in lead if r[:ci] == lead[ri][:ci]) > 1:
                        label += ' (row %d)' % (first + ri + 1)
                shown = cell['clean']
                for it in found:
                    if ASYM in shown:
                        shown = shown.replace(ASYM, ' ' + asym_shown(it['uncs']) + ' ', 1)
                shown = tidy(shown) + ('  %s' % row[ci + 1]['clean'] if ci + 1 < len(row) and len(found) == 1
                                       and re.fullmatch(r'\s*[±∓].*', row[ci + 1]['clean']) else '')
                for it in found:
                    it.update({'table': name, 'row': first + ri + 1, 'col': ci + 1, 'label': clip(label, 60),
                               'head': clip(heads[ci] if ci < len(heads) else '', 50), 'cell': clip(shown, 50),
                               'file': t['file'], 'line': t['line']})
                    out.append(it)
    return out


def asym_shown(uncs):
    """How an asymmetric uncertainty is printed in the report: +0.08/−0.05."""
    a = [u for u in uncs if '/' in u]
    return a[-1].replace('/-', '/−') if a and a[-1] != '+?/-?' else '(+/−)'


def diff_side(b, known):
    """What the comparison needs from one version: sentences, value items, table values."""
    doc, caps, inv = b['doc'], b['caps'], b['inv']
    sents = all_sentences(doc, caps, inv)
    skeys = unit_keys(doc)
    for k, x in enumerate(sents):
        x['idx'] = k
        if x['kind'] == 'prose':
            x['skey'], x['sec'] = skeys[x['para']['unit']], sec_label(doc, x['para'])
        else:
            x['skey'], x['sec'] = ('caption',), 'captions'
        x['tok'] = dup_tokens(x['s']['wv'])
    asym = asym_formulas(inv)
    items = {'text': [], 'cap': []}
    for x in sents:
        s, start = x['s'], 0
        for cls, t in s.get('values', ()):
            v = value_parts(cls, t)
            if not v:
                continue
            sign, start = sign_of(s['num'], v['written'], start)
            uncs = v['uncs']
            if '+?/-?' in uncs:
                ctx = 'caption' if x['kind'] == 'caption' else 'text'
                cand = [a for a in asym.get(s['file'], ()) if a[3] == ctx and a[1] == v['num']
                        and s['line'] <= a[0] <= s['line'] + (40 if ctx == 'caption' else 15)]
                if cand:
                    uncs = tuple(min(cand)[2] if u == '+?/-?' else u for u in uncs)
            shown = t.replace('(+/−)', asym_shown(uncs))
            unit = '%' if v['pct'] else v['unit']
            snum = ('-' if sign == '-' else '') + v['num']
            items['cap' if x['kind'] == 'caption' else 'text'].append({
                'cls': cls, 'value': ('−' if sign == '-' else '+' if sign == '+' else '') + shown, 'num': v['num'],
                'snum': snum, 'uncs': uncs, 'pct': v['pct'], 'pow': v['pow'], 'unit': unit,
                'lkey': (snum, uncs, v['pct'], v['pow']), 'file': s['file'], 'line': s['line'],
                'sent': x['idx'], 'rel': x['idx'] / float(max(1, len(sents))), 'skey': x['skey'], 'section': x['sec']})
            x.setdefault('vkeys', []).append((snum, uncs, v['pct'], v['pow'], unit))   # what the words do not show
    small = Counter()
    for p in doc.paras:
        if not doc.units[p['unit']]['dropped']:
            for w in p['small']:
                small.add(w)
    acr = Counter()
    kn = KNOWN_ACR | {k.upper() for k in known}
    for x in sents:
        for a in find_acronyms(x['s']['wv'], kn):
            acr.add(a)
    return {'doc': doc, 'inv': inv, 'sents': sents, 'text': items['text'], 'cap': items['cap'],
            'tabs': table_items(inv), 'small': small, 'acr': acr}


# ---- sentences
def bag_of(tokens):
    c = {}
    for t in tokens:
        c[t] = c.get(t, 0) + 1
    return c


def overlap(a, b):
    return sum(min(n, b.get(k, 0)) for k, n in a.items())


def in_order(pairs):
    """The largest set of pairs (i, j) whose j increase with i (a longest increasing run)."""
    pairs = sorted(pairs)
    tails, at, prev = [], [], [None] * len(pairs)
    for k, (i, j) in enumerate(pairs):
        p = bisect.bisect_left(tails, j)
        if p == len(tails):
            tails.append(j)
            at.append(k)
        else:
            tails[p], at[p] = j, k
        prev[k] = at[p - 1] if p else None
    out, k = set(), (at[-1] if at else None)
    while k is not None:
        out.add(pairs[k])
        k = prev[k]
    return out


def align_sentences(old, new):
    """Pair the sentences of two versions by their words.  Identical sentences first, then pairs
    with a Dice overlap of at least 0.5 anywhere, then pairs of at least 0.3 inside the gaps
    between pairs that kept their order.  A sentence cut in two, or two joined into one, is
    recognised when the unpaired part stands next to the paired one.  Returns
    (pairs old->new, splits new->old, merges old->new, pairs that kept their order)."""
    to, tn = [x['tok'] for x in old], [x['tok'] for x in new]
    bo, bn = [bag_of(t) for t in to], [bag_of(t) for t in tn]
    no, nn = max(1, len(to)), max(1, len(tn))
    pairs, used = {}, set()
    same = {}
    for j, t in enumerate(tn):
        same.setdefault(tuple(t), []).append(j)
    for i, t in enumerate(to):
        q = [j for j in same.get(tuple(t), ()) if j not in used]
        if q:
            j = min(q, key=lambda j: abs(j / float(nn) - i / float(no)))
            pairs[i] = j
            used.add(j)

    def dice(i, j):
        c = overlap(bo[i], bn[j])
        return 2.0 * c / max(1, len(to[i]) + len(tn[j])), c
    post = {}
    for j in range(len(tn)):
        if j not in used:
            for w in bn[j]:
                post.setdefault(w, []).append(j)
    common = max(8, 0.2 * len(tn))
    scored = []
    for i in range(len(to)):
        if i in pairs or not bo[i]:
            continue
        cand = {}
        for w in bo[i]:
            js = post.get(w, ())
            if len(js) <= common:
                for j in js:
                    cand[j] = cand.get(j, 0) + 1
        for j in sorted(cand, key=lambda j: (-cand[j], j))[:12]:
            d, c = dice(i, j)
            if d >= 0.5:
                scored.append((-d, abs(j / float(nn) - i / float(no)), i, j))
    for _, _, i, j in sorted(scored):
        if i not in pairs and j not in used:
            pairs[i] = j
            used.add(j)
    anchors = sorted(in_order(pairs.items()))
    func = DET_WORDS | PREP_WORDS | STOP_WORDS | set(PLACEHOLDERS)
    for (i0, j0), (i1, j1) in zip([(-1, -1)] + anchors, anchors + [(len(to), len(tn))]):
        go = [i for i in range(i0 + 1, i1) if i not in pairs]
        gn = [j for j in range(j0 + 1, j1) if j not in used]
        sc = []
        for i in go:
            for j in gn:
                d, c = dice(i, j)
                if d >= 0.3 and sum(min(n, bn[j].get(k, 0)) for k, n in bo[i].items() if k not in func) >= 3:
                    sc.append((-d, i, j))
        for _, i, j in sorted(sc):
            if i not in pairs and j not in used:
                pairs[i] = j
                used.add(j)
    back = {j: i for i, j in pairs.items()}

    def rest_of(a, b):
        return {k: n - b.get(k, 0) for k, n in a.items() if n > b.get(k, 0)}
    def part_of(k, bk, nk, others, near):
        """The best partner of an unpaired sentence k: a sentence of the other version whose words
        hold most of k's, and whose own pair leaves out the words that k has.  -> index or None."""
        best = None
        for p, q, bp, bq in others:
            if overlap(bk, bp) < 0.5 * nk:
                continue
            rest = overlap(rest_of(bp, bq), bk) / float(nk)
            if rest >= (0.35 if abs(near(q) - k) <= 3 else 0.5) and (best is None or rest > best[0]):
                best = (rest, p)
        return best[1] if best else None
    splits, merges = {}, {}
    for j in range(len(tn)):
        if j not in used and len(tn[j]) >= 4:
            cand = [(i, jj, bo[i], bn[jj]) for jj, i in back.items() if old[i]['skey'] == new[j]['skey']]
            i = part_of(j, bn[j], len(tn[j]), cand, lambda jj: jj)
            if i is not None:
                splits[j] = i
    for i in range(len(to)):
        if i not in pairs and len(to[i]) >= 4:
            cand = [(j, ii, bn[j], bo[ii]) for ii, j in pairs.items() if old[ii]['skey'] == old[i]['skey']]
            j = part_of(i, bo[i], len(to[i]), cand, lambda ii: ii)
            if j is not None:
                merges[i] = j
    return pairs, splits, merges, in_order(pairs.items())


def word_edits(a, b, most=8):
    """The words that differ between two sentences, as short "old" -> "new" pieces."""
    wa, wb = a.split(), b.split()
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        x, y = clip(' '.join(wa[i1:i2]), 70), clip(' '.join(wb[j1:j2]), 70)
        out.append('"%s" -> "%s"' % (x, y) if x and y else '- "%s"' % x if x else '+ "%s"' % y)
    if len(out) > most:
        return out[:most] + ['… %d more' % (len(out) - most)]
    return out


def shown_sentence(s):
    t = s['num'].replace(ASYM, '(+/−)')
    return tidy(re.sub(UNK, '\\\\', ''.join(ch for ch in t if ch not in PRIVATE or ch == UNK)))


def sentence_entries(O, N):
    """Every sentence that changed, moved, was cut, joined, deleted or added, in reading order."""
    so, sn = O['sents'], N['sents']
    pairs, splits, merges, kept = align_sentences(so, sn)
    entries, map_old, map_new = [], {}, {}
    back = {j: i for i, j in pairs.items()}
    for i in range(len(so)):
        if i in merges:
            continue
        if i in pairs:
            j = pairs[i]
            olds = sorted([i] + [k for k, jj in merges.items() if jj == j])
            news = sorted([j] + [k for k, ii in splits.items() if ii == i])
        else:
            olds, news = [i], []
        for a in olds:
            map_old[a] = set(news)
        for b_ in news:
            map_new[b_] = set(olds)
        same_words = (len(olds) == 1 and len(news) == 1 and so[i]['tok'] == sn[news[0]]['tok']
                      and so[i].get('vkeys') == sn[news[0]].get('vkeys'))
        moved = bool(news) and ((i, pairs[i]) not in kept or so[i]['skey'] != sn[pairs[i]]['skey'])
        other_sec = bool(news) and so[i]['skey'] != sn[pairs[i]]['skey']
        if same_words and not moved:
            continue
        if not news:
            kind = 'deleted'
        elif len(news) > 1:
            kind = 'cut in %d' % len(news)
        elif len(olds) > 1:
            kind = 'joined from %d' % len(olds)
        elif same_words:
            kind = 'same words'
        else:
            kind = 'changed'
        entries.append({'kind': kind, 'moved': 'to another section' if other_sec else 'moved' if moved else '',
                        'old': olds, 'new': news, 'section': so[i]['sec'], 'skey': so[i]['skey'],
                        'new_section': sn[news[0]]['sec'] if other_sec else '', 'order': (i, 0)})
    for j in range(len(sn)):
        if j in back or j in splits:
            continue
        prev = [back[k] for k in range(j - 1, -1, -1) if k in back][:1]
        map_new[j] = set()
        entries.append({'kind': 'added', 'moved': '', 'old': [], 'new': [j], 'section': sn[j]['sec'],
                        'skey': sn[j]['skey'], 'new_section': '', 'order': ((prev[0] if prev else -1), 1, j)})
    order_sec = []
    for x in so:
        if x['skey'] not in order_sec:
            order_sec.append(x['skey'])
    for x in sn:
        if x['skey'] not in order_sec:
            order_sec.append(x['skey'])
    entries.sort(key=lambda e: (order_sec.index(e['skey']), e['order']))
    for e in entries:
        e['old_text'] = [{'at': where(so[k]['s']), 'text': shown_sentence(so[k]['s'])} for k in e['old']]
        e['new_text'] = [{'at': where(sn[k]['s']), 'text': shown_sentence(sn[k]['s'])} for k in e['new']]
        if e['old'] and e['new'] and e['kind'] != 'same words':
            a = ' '.join(x['text'] for x in e['old_text'])
            b_ = ' '.join(x['text'] for x in e['new_text'])
            r = difflib.SequenceMatcher(None, a.split(), b_.split(), autojunk=False).ratio()
            e['edits'] = (word_edits(a, b_) or ['the words agree; a value differs, see G1']) if r >= 0.5 \
                else ['rewritten']
        del e['order']
    stats = {'old': len(so), 'new': len(sn),
             'unchanged_in_place': len(so) - sum(len(e['old']) for e in entries)}
    for k in ('changed', 'same words', 'deleted', 'added'):
        stats[k] = sum(1 for e in entries if e['kind'] == k)
    stats['cut'] = sum(1 for e in entries if e['kind'].startswith('cut'))
    stats['joined'] = sum(1 for e in entries if e['kind'].startswith('joined'))
    stats['moved'] = sum(1 for e in entries if e['moved'])
    return entries, map_old, map_new, stats


# ---- values
def change_words(o, n):
    w = []
    if o['snum'][:1] == '-' and n['snum'][:1] != '-' or o['snum'][:1] != '-' and n['snum'][:1] == '-':
        w.append('sign changed')
    if o['num'] != n['num']:
        w.append('rounded' if coarser_of(n['num'], o['num']) else 'more digits' if coarser_of(o['num'], n['num'])
                 else 'digits changed')
    if o['uncs'] != n['uncs']:
        w.append('uncertainty dropped' if not n['uncs'] else 'uncertainty added' if not o['uncs']
                 else 'uncertainty rounded' if unc_coarser(n['uncs'], o['uncs']) else 'uncertainty changed')
    if o['pct'] != n['pct']:
        w.append('percent sign dropped' if o['pct'] else 'percent sign added')
    if o['pow'] != n['pow']:
        w.append('power of ten changed')
    if o['unit'] != n['unit'] and not (o['pct'] or n['pct']):
        w.append('unit written' if not o['unit'] else 'unit dropped' if not n['unit'] else 'unit changed')
    return ', '.join(w) or 'written differently'


def related(o, n):
    if o['pct'] != n['pct'] or o['pow'] != n['pow']:
        return False
    return o['num'] == n['num'] or coarser_of(n['num'], o['num']) or coarser_of(o['num'], n['num'])


def match_values(O, N, map_old):
    """Account for every value of O in N: in place (in the sentence its sentence became), moved,
    changed in its sentence, or left; the rest of N is new."""
    used = set()
    byk = {}
    for k, v in enumerate(N):
        byk.setdefault(v['lkey'], []).append(k)
    res = {'in_place': 0, 'moved': [], 'changed': [], 'left': [], 'new': []}
    rest = []
    for o in O:
        tgt = map_old.get(o['sent'], set())
        c = [k for k in byk.get(o['lkey'], ()) if k not in used and N[k]['sent'] in tgt and unit_ok(o, N[k])]
        if c:
            k = min(c, key=lambda k: (N[k]['unit'] != o['unit'], N[k]['sent']))
            used.add(k)
            if N[k]['skey'] != o['skey']:
                res['moved'].append((o, N[k], 'with its sentence, to another section'))
            elif N[k]['unit'] != o['unit']:
                res['changed'].append((o, N[k], change_words(o, N[k])))
            else:
                res['in_place'] += 1
        else:
            rest.append(o)
    rest2 = []
    for o in rest:
        c = [k for k in byk.get(o['lkey'], ()) if k not in used and unit_ok(o, N[k])]
        if c:
            k = min(c, key=lambda k: (N[k]['skey'] != o['skey'], abs(N[k]['rel'] - o['rel'])))
            used.add(k)
            res['moved'].append((o, N[k], 'to another sentence of its section' if N[k]['skey'] == o['skey']
                                 else 'to another section'))
        else:
            rest2.append(o)
    groups = {}
    for o in rest2:
        groups.setdefault(frozenset(map_old.get(o['sent'], ())), []).append(o)
    left = []
    for tgt, os_ in groups.items():
        cand = [k for k, v in enumerate(N) if k not in used and v['sent'] in tgt]
        for o in os_:
            rel = [k for k in cand if k not in used and related(o, N[k])]
            if not rel:
                same = [k for k in cand if k not in used and N[k]['cls'] == o['cls'] and N[k]['pct'] == o['pct']]
                mine = [x for x in os_ if x['cls'] == o['cls'] and x['pct'] == o['pct']]
                rel = same if len(same) == 1 and len(mine) == 1 else []
            if rel:
                k = min(rel, key=lambda k: (N[k]['num'] != o['num'], N[k]['sent'], N[k]['line']))
                used.add(k)
                res['changed'].append((o, N[k], change_words(o, N[k])))
            else:
                left.append(o)
    res['left'] = sorted(left, key=lambda o: o['sent'])
    res['new'] = [N[k] for k in range(len(N)) if k not in used]
    return res


def printed_in(o, S, skip=()):
    """Where side S still prints the value o: other places in the running text, captions and
    table cells with the same value and uncertainty; at a finer rounding; or the numeral with
    another uncertainty (a hint only)."""
    text = [n for n in S['text'] if id(n) not in skip and n['lkey'] == o['lkey'] and unit_ok(o, n)]
    exact, finer, other = [], [], []
    for n in S['cap']:
        if id(n) in skip or n['pct'] != o['pct'] or n['pow'] != o['pow'] or not unit_ok(o, n):
            continue
        d = 'caption %s' % where(n)
        (exact if exact_print(o, n) else finer if finer_print(o, n) else
         other if n['snum'] == o['snum'] else []).append(d + ': ' + n['value'])
    for c in S['tabs']:
        d = 'table %s, row %d%s%s: %s' % (c['table'], c['row'], ' "%s"' % c['label'] if c['label'] else '',
                                          ', column "%s"' % c['head'] if c['head'] else '', c['cell'])
        (exact if exact_print(o, c) else finer if finer_print(o, c) else
         other if c['snum'] == o['snum'] else []).append(d)
    return text, exact, finer, other


def value_status(o, S, skip=()):
    text, exact, finer, other = printed_in(o, S, skip)
    if text:
        st, where_ = 'removed here; still in the running text', ['%s at %s' % (n['value'], where(n)) for n in text]
    elif exact:
        st, where_ = 'still in a table or caption', exact
    elif finer:
        st, where_ = 'still in a table or caption at a finer rounding', finer
    else:
        st, where_ = 'no longer printed exactly anywhere', []
    hint = [] if text or exact else ['the numeral also stands, with another uncertainty or none, in ' + x
                                      for x in other[:3]]
    return st, where_[:3], hint


def near_forms(o, S, pool):
    """Forms of the same value in the running text of S at another rounding (12.4% for 12.43%)."""
    out = []
    for n in pool:
        if n['pct'] == o['pct'] and n['pow'] == o['pow'] and unit_ok(o, n) and n['snum'][:1] == o['snum'][:1] and (
                coarser_of(n['num'], o['num']) or coarser_of(o['num'], n['num'])):
            t = '%s at %s' % (n['value'], where(n))
            if t not in out:
                out.append(t)
    return out[:3]


def value_report(O, N, OS, NS, map_old):
    """G1 for one kind of place (running text or captions)."""
    m = match_values(O, N, map_old)
    sents_new = NS['sents']

    def item(v):
        return {'class': v['cls'], 'value': v['value'], 'file': v['file'], 'line': v['line'], 'section': v['section']}
    left = []
    pool_new = m['new'] + [n for _, n, _ in m['changed']]
    for o in m['left']:
        st, wh, hint = value_status(o, NS)
        tgt = sorted(map_old.get(o['sent'], ()))
        left.append(dict(item(o), status=st, where_in_new=wh, hint=hint,
                         new_text_has=near_forms(o, NS, pool_new),
                         sentence_now=[where(sents_new[j]['s']) for j in tgt]))
    changed = []
    for o, n, what in m['changed']:
        if (n['snum'], n['uncs'], n['pow']) == (o['snum'], o['uncs'], o['pow']):
            st, wh, hint = 'the same digits still stand in its sentence', [], []
        else:
            st, wh, hint = value_status(o, NS, skip={id(n)})
        changed.append({'old': item(o), 'new': item(n), 'what': what, 'old_form_status': st, 'old_form_where': wh,
                        'hint': hint})
    moved = [{'old': item(o), 'new': item(n), 'how': how} for o, n, how in m['moved']]
    pool_old = m['left'] + [o for o, _, _ in m['changed']]
    new = []
    for n in m['new']:
        text, exact, finer, other = printed_in(n, OS)
        if n['section'] == 'captions':
            text = [o for o in OS['text'] if o['lkey'] == n['lkey'] and unit_ok(o, n)]
            exact = [x for x in exact if not x.startswith('caption')]
        if text:
            st, wh = 'in the running text of OLD', ['%s at %s' % (o['value'], where(o)) for o in text]
        else:
            st, wh = ('in a table or caption of OLD', exact) if exact else ('not printed in OLD', [])
        new.append(dict(item(n), status=st, where_in_old=wh[:3], old_text_had=near_forms(n, OS, pool_old)))
    return {'old_total': len(O), 'new_total': len(N), 'in_place': m['in_place'], 'left': left, 'changed': changed,
            'moved': moved, 'new': new,
            'no_longer_printed': sum(1 for x in left if x['status'].startswith('no longer'))
            + sum(1 for x in changed if x['old_form_status'].startswith('no longer'))}


def section_rows(doc):
    rows = []
    keys = unit_keys(doc)
    for i, u in enumerate(doc.units):
        if u['dropped']:
            continue
        kids = [j for j, v in enumerate(doc.units) if v['parent'] == i and not v['dropped']]
        ps = [p for p in doc.paras if p['unit'] == i or (u['level'] <= 1 and p['unit'] in kids)]
        rows.append({'title': ('  ' if u['level'] == 2 else '') + ((u['num'] + ' ') if u['num'] else '') + u['title'],
                     'key': keys[i], 'words': sum(p['words'] for p in ps),
                     'sentences': sum(len(p['sents']) for p in ps), 'values': sum(len(p['values']) for p in ps)})
    return rows


def counter_diff(a, b):
    """-> (only in a, only in b, in both with a different count), each as sorted lists."""
    lost = sorted(k for k in a if k not in b)
    added = sorted(k for k in b if k not in a)
    changed = sorted(k for k in a if k in b and a[k] != b[k])
    return lost, added, changed


def diff_tables(old, new):
    """Compare the cells of tables with the same label (or the same position)."""
    def keyed(inv):
        out, seen = [], set()
        for i, t in enumerate(inv.tables):
            k = t['key'] or '#%d' % (i + 1)
            while k in seen:
                k += "'"
            seen.add(k)
            out.append((k, t))
        return out
    ko, kn = keyed(old), keyed(new)
    dn = dict(kn)
    do = dict(ko)
    res = {'only_in_old': [k for k, _ in ko if k not in dn], 'only_in_new': [k for k, _ in kn if k not in do],
           'cells': [], 'rows': [], 'tables_compared': 0}

    def nums(c):
        return [plain_num(m.group(0)) for m in NUM_RE.finditer(c)]

    def cells(k, r, a, b):
        for c in range(max(len(a), len(b))):
            x = a[c] if c < len(a) else ''
            y = b[c] if c < len(b) else ''
            if x != y:
                res['cells'].append({'table': k, 'row': r, 'column': c + 1, 'row_label': clip(a[0] if a else '', 30),
                                     'old': x, 'new': y, 'numbers_changed': nums(x) != nums(y)})
    for k, t in ko:
        if k not in dn:
            continue
        res['tables_compared'] += 1
        ro, rn = t['rows'], dn[k]['rows']
        if len(ro) == len(rn):
            for r, (a, b) in enumerate(zip(ro, rn)):
                cells(k, r + 1, a, b)
            continue
        sm = difflib.SequenceMatcher(None, [tuple(r) for r in ro], [tuple(r) for r in rn], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                continue
            if tag == 'replace' and i2 - i1 == j2 - j1:
                for d in range(i2 - i1):
                    cells(k, i1 + d + 1, ro[i1 + d], rn[j1 + d])
                continue
            for i in range(i1, i2):
                res['rows'].append({'table': k, 'what': 'row only in OLD', 'row': i + 1, 'text': ' | '.join(ro[i])})
            for j in range(j1, j2):
                res['rows'].append({'table': k, 'what': 'row only in NEW', 'row': j + 1, 'text': ' | '.join(rn[j])})
    res['numbers_changed'] = sum(1 for c in res['cells'] if c['numbers_changed']) + sum(
        1 for r in res['rows'] if NUM_RE.search(r['text']))
    return res


def section_g(old, new, known):
    G = {'old': old['res']['files'], 'new': new['res']['files']}
    O, N = diff_side(old, known), diff_side(new, known)
    entries, map_old, map_new, sstats = sentence_entries(O, N)
    G['numbers_text'] = value_report(O['text'], N['text'], O, N, map_old)
    G['numbers_text']['small_changed'] = [{'word': w, 'old': O['small'].get(w, 0), 'new': N['small'].get(w, 0)}
                                          for w in sorted(set(O['small']) | set(N['small']))
                                          if O['small'].get(w, 0) != N['small'].get(w, 0)]
    G['numbers_captions'] = value_report(O['cap'], N['cap'], O, N, map_old)
    G['tables'] = diff_tables(O['inv'], N['inv'])

    def simple(name, fo, fn, show=lambda k: k):
        co, cn = Counter_of(fo), Counter_of(fn)
        l, a, c = counter_diff(co, cn)
        G[name] = {'old_total': sum(co.values()), 'new_total': sum(cn.values()), 'old_distinct': len(co),
                   'new_distinct': len(cn), 'lost': [show(k) for k in l], 'added': [show(k) for k in a],
                   'count_changed': [{'item': show(k), 'old': co[k], 'new': cn[k]} for k in c]}
    simple('citation_keys', (c['key'] for c in O['inv'].cites), (c['key'] for c in N['inv'].cites))
    simple('labels', (l['key'] for l in O['inv'].labels), (l['key'] for l in N['inv'].labels))
    simple('reference_targets', (k for r in O['inv'].refs for k in r['keys']),
           (k for r in N['inv'].refs for k in r['keys']))
    simple('formulas', ((f['kind'], f['text']) for f in O['inv'].formulas
                        if not (f['kind'] == 'inline' and is_value_formula(f['text']))),
           ((f['kind'], f['text']) for f in N['inv'].formulas
            if not (f['kind'] == 'inline' and is_value_formula(f['text']))), show=lambda k: '%s  %s' % (k[0], k[1]))
    simple('acronyms', (k for k, n in O['acr'].items() for _ in range(n)),
           (k for k, n in N['acr'].items() for _ in range(n)))
    # verdict and hedge words, counted over each group of sentences that changed
    so, sn = O['sents'], N['sents']
    rows, moved = [], []
    for name, rx in HEDGES:
        rows.append({'word': name, 'old': sum(len(rx.findall(x['s']['wv'])) for x in so),
                     'new': sum(len(rx.findall(x['s']['wv'])) for x in sn)})
    for e in entries:
        if e['kind'] == 'same words':
            continue
        for name, rx in HEDGES:
            a = sum(len(rx.findall(so[k]['s']['wv'])) for k in e['old'])
            b = sum(len(rx.findall(sn[k]['s']['wv'])) for k in e['new'])
            if a != b:
                moved.append({'word': name, 'old_count': a, 'new_count': b,
                              'what': 'lost with its sentence' if not e['new'] else 'gained in an added sentence'
                              if not e['old'] else 'lost' if a > b else 'gained',
                              'old_at': [where(so[k]['s']) for k in e['old']],
                              'new_at': [where(sn[k]['s']) for k in e['new']]})
    G['hedges'] = {'counts': rows, 'changes': moved}
    ro, rn = section_rows(old['doc']), section_rows(new['doc'])
    dn = {r['key']: r for r in rn}
    do = {r['key']: r for r in ro}
    sec = []
    for r in ro:
        n = dn.get(r['key'])
        sec.append({'title': r['title'], 'old': [r['words'], r['sentences'], r['values']],
                    'new': [n['words'], n['sentences'], n['values']] if n else None})
    for r in rn:
        if r['key'] not in do:
            sec.append({'title': r['title'], 'old': None, 'new': [r['words'], r['sentences'], r['values']]})
    G['sections'] = sec
    G['sentences'] = {'counts': sstats, 'entries': entries}
    return G


# ----------------------------------------------------------------------------------------
# text of the added sections
# ----------------------------------------------------------------------------------------
BAR = '=' * 100


def banner(L, title):
    L.extend([BAR, title, BAR])


def more(L, items, shown, indent='  '):
    if len(items) > shown:
        L.append('%s… and %d more (raise --max-flags, or --max-flags 0 for all)' % (indent, len(items) - shown))


def cut(items, maxn):
    return items if not maxn else items[:maxn]


def flag_counts(E, F, H):
    return [
        ('E(a) number-list paragraphs', len(E['a'])),
        ('E(a) paragraphs with three or more multiples or fractions in words', len(E['a_words'])),
        ('E(b) runs of three or more sentences of at most 14 words', sum(1 for r in E['b'] if r['kind'] == 'short')),
        ('E(b) runs of three or more sentences of at least 30 words', sum(1 for r in E['b'] if r['kind'] == 'long')),
        ('E(c) word sequences used four times or more (distinct frames)', len(E['c']['frames'])),
        ('E(c) uses of the seven stock phrases', sum(f['count'] for f in E['c']['fixed'])),
        ('E(d) sequences of eight or more words that occur twice or more', len(E['d'])),
        ('E(e) three or more consecutive sentences with the same first word', len(E['e'])),
        ('E(f) sentences of at least 45 words', len(E['f'])),
        ('E(g) sentences in bookkeeping register', len(E['g']['sentences'])),
        ('F    headline values not found in the body sections, captions or tables', F['not_found']),
        ('H1   acronyms: undefined, or used before the definition', len(H['acronyms']['flags'])),
        ('H2   floats and references: order, missing or unused labels', len(H['floats']['flags'])),
        ('H2   pointer sentences that close a paragraph', len(H['floats']['handoffs'])),
        ('H3   captions whose opening or length differs from the usual form', len(H['captions']['flags'])),
        ('H4   terms spelled in more than one way', len(H['terms']['flags'])),
        ('H5   "It is found that" openings', len(H['voice']['it_is_found_that'])),
    ]


def text_e(E, maxn):
    L = []
    add = L.append
    banner(L, 'E. PASSAGES TO REREAD')
    add('Each entry asks for a second look at a passage; none is an error by itself. The corpus papers raise')
    add('the same flags (see README.md). Listed: at most %s per kind.' % (maxn or 'all'))
    add('')
    add('(a) number-list paragraphs: %d   [six or more quoted values, more than five per 100 words in a' % len(E['a']))
    add('    paragraph of 40 words or more, or two or more values with an uncertainty]')
    for x in cut(E['a'], maxn):
        add('  %s  [%s]  %s  (%d words)' % (where(x), clip(x['section'], 34), x['why'], x['words']))
        add('      "%s"' % x['first_words'])
        add('      ' + clip('  '.join(x['list']), 150))
        if x['in_words']:
            add('      in words: ' + clip(', '.join(x['in_words']), 140))
    more(L, E['a'], len(cut(E['a'], maxn)))
    add('    paragraphs with three or more multiples or fractions in words ("twice", "half", "three times",')
    add('    "one third"): %d' % len(E['a_words']))
    for x in cut(E['a_words'], maxn):
        add('  %s  [%s]  %s: %s' % (where(x), clip(x['section'], 34), x['why'], clip(', '.join(x['in_words']), 90)))
    more(L, E['a_words'], len(cut(E['a_words'], maxn)))
    add('')
    sh = [r for r in E['b'] if r['kind'] == 'short']
    lo = [r for r in E['b'] if r['kind'] == 'long']
    add('(b) runs inside one paragraph: %d of three or more sentences of at most 14 words, %d of three or more'
        % (len(sh), len(lo)))
    add('    sentences of at least 30 words')
    for label, rows in (('short', sh), ('long ', lo)):
        for x in cut(rows, maxn):
            add('  %s  %s:%d-%d  words %s  "%s"' % (label, x['file'], x['line'], x['last_line'],
                                                    ' '.join(map(str, x['lengths'])), clip(x['first_words'], 70)))
        more(L, rows, len(cut(rows, maxn)))
    add('')
    fr = E['c']['frames']
    add('(c) repeated frames: %d word sequences of three to six words occur four times or more' % len(fr))
    add('    [formulas = MATH, numbers = NUM, cross-references = REF; not listed: sequences of function words,')
    add('    names, a bare noun phrase such as "the signal region", a preposition with a single noun]')
    for x in cut(fr, maxn):
        add('  %3d×  %-44s %s' % (x['count'], clip(x['frame'], 44), ', '.join(x['at'])))
    more(L, fr, len(cut(fr, maxn)))
    hit = [f for f in E['c']['fixed'] if f['count']]
    add('    seven stock phrases (two defining formulas, five phrases the older checkers flagged): %d uses'
        % sum(f['count'] for f in hit))
    for f in hit:
        add('  %3d×  %-44s %s' % (f['count'], '"%s"' % f['frame'], ', '.join(f['at'])))
    zero = [f['frame'] for f in E['c']['fixed'] if not f['count']]
    if zero:
        add('    not found: ' + ', '.join('"%s"' % z for z in zero))
    add('')
    add('(d) sequences of eight or more words that occur twice or more: %d   [running text and captions]' % len(E['d']))
    for x in cut(E['d'], maxn):
        add('  %d words, %d×: "%s"' % (x['words'], x['count'], clip(x['text'], 120)))
        add('      at ' + '; '.join(x['at'][:4]) + (' …' if len(x['at']) > 4 else '')
            + ('   (eight or more of these words also at ' + '; '.join(x['part_of_it_also_at'][:3]) + ')'
               if x['part_of_it_also_at'] else ''))
    more(L, E['d'], len(cut(E['d'], maxn)))
    add('')
    add('(e) three or more consecutive sentences of a paragraph that open with the same word: %d' % len(E['e']))
    for x in cut(E['e'], maxn):
        add('  "%s" × %d  %s:%d-%d  [%s]  "%s"' % (x['word'], x['count'], x['file'], x['line'], x['last_line'],
                                                    clip(x['section'], 30), clip(x['first_words'], 60)))
    more(L, E['e'], len(cut(E['e'], maxn)))
    add('')
    add('(f) sentences of at least 45 words: %d' % len(E['f']))
    for x in cut(sorted(E['f'], key=lambda x: -x['words']), maxn):
        add('  %3d words  %s  %s"%s"' % (x['words'], where(x), '(list or colon) ' if x['list_like'] else '',
                                         clip(x['first_words'], 90)))
    more(L, E['f'], len(cut(E['f'], maxn)))
    add('')
    g = E['g']
    add('(g) bookkeeping register: %d sentences (%s%% of the sentences in scope) narrate how the work was run'
        % (len(g['sentences']), fmt(g['share_percent'])))
    add('    or recorded. A statement that bears on the validity of a result stays, once, where it applies; look')
    add('    for the same fact repeated, or a rule given a sentence of its own before each outcome.')
    if g['words_counted']:
        add('    ' + clip(', '.join('%s: %d' % kv for kv in g['words_counted'].items()), 160))
    add('    %-8s %-52s %9s %12s %7s' % ('no.', 'section (with its subsections)', 'sentences', 'bookkeeping', 'share'))
    for r in g['sections']:
        if r['level'] == 2 and not r['bookkeeping']:
            continue
        add('    %-8s %-52s %9d %12d %6s%%' % (r['num'] or '-', clip(('  ' if r['level'] == 2 else '') + r['title'], 52),
                                               r['sentences'], r['bookkeeping'], fmt(r['share_percent'])))
    for x in cut(g['sentences'], maxn):
        add('  %s  [%s]  %s' % (where(x), x['what'], x['text']))
    more(L, g['sentences'], len(cut(g['sentences'], maxn)))
    add('')
    return L


def text_f(F, maxn):
    L = []
    add = L.append
    banner(L, 'F. HEADLINE NUMBERS')
    parts = (['the abstract'] if F['has_abstract'] else []) + (
        ['the introduction ("%s")' % F['introduction']] if F['introduction'] else []) + [
        'the conclusions ("%s")' % t for t in F['conclusions']]
    add('Values with a percent sign or an uncertainty in ' + (', '.join(parts) or 'no part that was recognised') + ':')
    add('%d distinct values. For each: every other place where the same value stands at the same or a finer'
        % len(F['values']))
    add('rounding (12.4%% matches 12.43). Tables read: %d. A table cell matches on the numeral alone.' % F['tables_read'])
    if not F['introduction'] and not F['conclusions']:
        add('NOTE: no introduction or conclusions heading was recognised; only the abstract is treated as front matter.')
    add('')
    for e in F['values']:
        add('  %-22s in %s' % (e['value'], '; '.join('%s %s' % (x['part'], where(x)) for x in e['in'])))
        for o in e['other_rounding_in_front_or_back']:
            add('        %s rounding in the %s: %s  %s' % (o['relation'], o['part'], o['value'], where(o)))
        if not e['elsewhere']:
            add('        NOT FOUND in the body sections, the captions or the tables')
            continue
        shown = cut(e['elsewhere'], maxn)
        for o in shown:
            if o['where'] == 'table':
                add('        table %s, row %d%s: %s' % (o['table'], o['row'],
                                                        ' "%s"' % o['row_label'] if o['row_label'] else '', o['value']))
            else:
                add('        %-7s %s  %s%s' % (o['where'], o['value'], where(o),
                                              '  [%s]' % clip(o['section'], 34) if o.get('section') else ''))
        more(L, e['elsewhere'], len(shown), '        ')
    add('')
    add('headline values found nowhere in the body sections, captions or tables: %d' % F['not_found'])
    for e in F['values']:
        if not e['found_in_body_or_tables']:
            add('  %-22s %s' % (e['value'], '; '.join('%s %s' % (x['part'], where(x)) for x in e['in'])))
    add('')
    return L


def text_h(H, maxn):
    L = []
    add = L.append
    banner(L, 'H. ACRONYMS, FLOATS AND REFERENCES, CAPTIONS, TERMS, VOICE')
    add('Checks taken over from style_check.py (hep-writing-skill) and andre_style_check.py (andre-wr-skill).')
    add('')

    def lst(items, text=True):
        for x in cut(items, maxn):
            add('  %s  %s' % (where(x), x['why']))
            if text and x.get('text'):
                add('      %s' % x['text'])
        more(L, items, len(cut(items, maxn)))
    a = H['acronyms']
    add('H1 acronyms: %d found; %d to look at' % (a['acronyms'], len(a['flags'])))
    lst(a['flags'])
    if a['notes']:
        add('  notes: ' + clip('; '.join('%s (%s)' % (x['why'], where(x)) for x in a['notes']), 300))
    add('')
    f = H['floats']
    add('H2 floats and references: %d floats (%d figures, %d tables with a caption), %d labels, %d references; '
        '%d to look at' % (f['floats'], f['numbered']['figure'], f['numbered']['table'], f['labels'],
                           f['references'], len(f['flags'])))
    lst(f['flags'])
    for x in f['notes']:
        add('  note: %s (%s)' % (x['why'], where(x)))
    add('   pointer sentences that close a paragraph (nothing after them reads the float): %d' % len(f['handoffs']))
    lst(f['handoffs'])
    add('')
    c = H['captions']
    add('H3 captions: %d; opening: %s; bare noun phrase %s%%; words: median %s, longest %s; sentences: median %s' % (
        c['captions'], ', '.join('%s %d' % kv for kv in c['opening'].items()) or '-', fmt(c['share_bare_percent']),
        fmt(c['median_words']), fmt(c['max_words']), fmt(c['median_sentences'])))
    add('   to look at (opens with an article or a clause, first sentence is a full sentence, over 100 words, "we"): %d'
        % len(c['flags']))
    lst(c['flags'])
    add('')
    t = H['terms']
    add('H4 term variants (hyphen against closed form, open against closed form, capitals, American and British')
    add('   spelling): %d' % len(t['flags']))
    lst(t['flags'], text=False)
    add('')
    v = H['voice']
    add('H5 passive voice (a form of "be" followed by a participle), share of sentences with at least one:')
    for r in v['passive']:
        add('   %-10s %5s%%   (%d of %d sentences)' % (r['part'], fmt(r['share_percent']), r['with_passive'], r['sentences']))
    add('   "It is found that" and similar openings: %d' % len(v['it_is_found_that']))
    lst(v['it_is_found_that'])
    p = v['paragraphs']
    add('   paragraphs of 8 or more sentences: %s%% of %d; longest paragraph: %s sentences, %s words '
        '(medians are in section C)' % (fmt(p['of_8_or_more_sentences_percent']), p['paragraphs'],
                                        fmt(p['longest_sentences']), fmt(p['longest_words'])))
    add('')
    return L


def text_g(G, maxn):
    L = []
    add = L.append
    banner(L, 'G. INVENTORY COMPARISON OF TWO VERSIONS (--diff)')
    add('OLD: ' + ', '.join(G['old']))
    add('NEW: ' + ', '.join(G['new']))
    add('What stands in one version and not in the other. Nothing here judges a change; account for every')
    add('line in the report to the authors. A value is one item with its sign, uncertainty, percent sign,')
    add('power of ten and unit ("(12.4 ± 0.3)%" is one item, not two numbers).')
    add('')
    n, c, t, s = G['numbers_text'], G['numbers_captions'], G['tables'], G['sentences']['counts']
    g3 = sum(len(G[k]['lost']) + len(G[k]['added']) + len(G[k]['count_changed'])
             for k in ('citation_keys', 'labels', 'reference_targets', 'formulas', 'acronyms'))
    add('Summary')
    add('  G1 running text: %d values in OLD, %d in NEW; %d in place, %d left their place, %d changed in their'
        % (n['old_total'], n['new_total'], n['in_place'], len(n['left']), len(n['changed'])))
    add('     sentence, %d moved, %d new; NO LONGER PRINTED EXACTLY ANYWHERE: %d'
        % (len(n['moved']), len(n['new']), n['no_longer_printed']))
    add('     captions: %d values in OLD, %d in NEW; %d left, %d changed, %d moved, %d new'
        % (c['old_total'], c['new_total'], len(c['left']), len(c['changed']), len(c['moved']), len(c['new'])))
    add('  G2 tables: %d cells differ, %d rows in one version only, NUMBERS CHANGED %d'
        % (len(t['cells']), len(t['rows']), t['numbers_changed']))
    add('  G3 citation keys, labels, references, formulas, acronyms: %d differences' % g3)
    add('  G4 sentences whose verdict or hedge words changed: %d'
        % len({(tuple(x['old_at']), tuple(x['new_at'])) for x in G['hedges']['changes']}))
    add('  G6 sentences: %d in OLD, %d in NEW; %d unchanged in place, %d changed, %d with the same words moved,'
        % (s['old'], s['new'], s['unchanged_in_place'], s['changed'], s['same words']))
    add('     %d cut in two or more, %d joined, %d deleted, %d added; %d of them moved'
        % (s['cut'], s['joined'], s['deleted'], s['added'], s['moved']))
    add('')

    def val(x):
        return '%s:%s' % (x['class'], x['value'])

    def values_block(R, title):
        add('%s: %d in OLD, %d in NEW; %d in place' % (title, R['old_total'], R['new_total'], R['in_place']))
        if not (R['left'] or R['changed'] or R['moved'] or R['new']):
            add('   none left its place, changed, moved or is new')
            return
        st = Counter_of(x['status'] for x in R['left'])
        add('   (a) left their place: %d%s' % (len(R['left']), ('   [' + '; '.join(
            '%s %d' % kv for kv in sorted(st.items())) + ']') if st else ''))
        for x in cut(R['left'], maxn):
            loud = x['status'].upper() if x['status'].startswith('no longer') else x['status']
            add('     %-28s %s  [%s]  -> %s' % (val(x), where(x), clip(x['section'], 30), loud))
            for w in x['where_in_new']:
                add('          %s' % w)
            for h in x['hint']:
                add('          %s' % h)
            if x['new_text_has']:
                add('          NEW text has: ' + '; '.join(x['new_text_has']))
            if x['sentence_now']:
                add('          its sentence is now %s' % ', '.join(x['sentence_now']))
        more(L, R['left'], len(cut(R['left'], maxn)), '     ')
        add('   (b) changed in their sentence: %d' % len(R['changed']))
        for x in cut(R['changed'], maxn):
            o, nw = x['old'], x['new']
            loud = x['old_form_status'].upper() if x['old_form_status'].startswith('no longer') \
                else x['old_form_status']
            add('     %s -> %s   %s -> %s  [%s]' % (val(o), val(nw), where(o), where(nw), clip(o['section'], 30)))
            add('          %s; the old form: %s%s' % (x['what'], loud,
                                                    (' (' + '; '.join(x['old_form_where']) + ')')
                                                    if x['old_form_where'] else ''))
            for h in x['hint']:
                add('          %s' % h)
        more(L, R['changed'], len(cut(R['changed'], maxn)), '     ')
        add('   (c) moved: %d' % len(R['moved']))
        for x in cut(R['moved'], maxn):
            o, nw = x['old'], x['new']
            add('     %-28s %s [%s] -> %s [%s]  %s' % (val(o), where(o), clip(o['section'], 26), where(nw),
                                                       clip(nw['section'], 26), x['how']))
        more(L, R['moved'], len(cut(R['moved'], maxn)), '     ')
        add('   (d) new: %d' % len(R['new']))
        for x in cut(R['new'], maxn):
            add('     %-28s %s  [%s]  -> %s' % (val(x), where(x), clip(x['section'], 30), x['status']))
            for w in x['where_in_old']:
                add('          %s' % w)
            if x['old_text_had']:
                add('          OLD text had: ' + '; '.join(x['old_text_had']))
        more(L, R['new'], len(cut(R['new'], maxn)), '     ')
    values_block(n, 'G1 NUMBERS IN THE RUNNING TEXT')
    if n['small_changed']:
        add('   small integers and number words whose count changed: ' + clip('; '.join(
            '%s %d->%d' % (x['word'], x['old'], x['new']) for x in n['small_changed']), 600))
    add('')
    values_block(c, 'G1 NUMBERS IN CAPTIONS')
    add('')
    add('G2 tables: %d compared; cells that differ: %d; rows only in one version: %d; NUMBERS CHANGED: %d%s' % (
        t['tables_compared'], len(t['cells']), len(t['rows']), t['numbers_changed'],
        '   (must be none)' if t['numbers_changed'] else ''))
    if t['only_in_old'] or t['only_in_new']:
        add('   tables only in OLD: %s; only in NEW: %s' % (', '.join(t['only_in_old']) or 'none',
                                                             ', '.join(t['only_in_new']) or 'none'))
    for x in cut(t['cells'], maxn):
        add('  table %s, row %d ("%s"), column %d: "%s" -> "%s"%s' % (
            x['table'], x['row'], x['row_label'], x['column'], clip(x['old'], 50), clip(x['new'], 50),
            '   NUMBER CHANGED' if x['numbers_changed'] else '   (text only)'))
    more(L, t['cells'], len(cut(t['cells'], maxn)))
    for x in cut(t['rows'], maxn):
        add('  table %s, %s (row %d): %s' % (x['table'], x['what'], x['row'], clip(x['text'], 110)))
    add('')
    add('G3 citation keys, labels, cross-references, formulas, acronyms   (an inline formula that holds only a')
    add('   value is compared in G1)')
    for key, label in (('citation_keys', 'citation keys'), ('labels', '\\label'), ('reference_targets', '\\ref targets'),
                       ('formulas', 'formulas'), ('acronyms', 'acronyms')):
        x = G[key]
        add('   %-14s OLD %d (%d distinct), NEW %d (%d distinct); lost %d, added %d, count changed %d' % (
            label, x['old_total'], x['old_distinct'], x['new_total'], x['new_distinct'], len(x['lost']),
            len(x['added']), len(x['count_changed'])))
        for name, items in (('lost ', x['lost']), ('added', x['added'])):
            for it in cut(items, maxn):
                add('     %s  %s' % (name, clip(it, 130)))
            more(L, items, len(cut(items, maxn)), '     ')
        if x['count_changed']:
            for it in cut(x['count_changed'], maxn):
                add('     count  %s  %d->%d' % (clip(it['item'], 110), it['old'], it['new']))
            more(L, x['count_changed'], len(cut(x['count_changed'], maxn)), '     ')
    add('')
    h = G['hedges']
    add('G4 verdict and hedge words, count in OLD -> NEW (* = changed):')
    line = '  '
    for r in h['counts']:
        item = '%s %d->%d%s' % (r['word'], r['old'], r['new'], '*' if r['old'] != r['new'] else '')
        if len(line) + len(item) > 104:
            add(line.rstrip(' ;'))
            line = '  '
        line += '  ' + item + ';'
    add(line.rstrip(' ;'))
    add('   changes, by sentence (the sentences themselves are in G6): %d' % len(h['changes']))
    for x in cut(h['changes'], maxn):
        add('     "%s" %s (%d -> %d)   OLD %s   NEW %s' % (x['word'], x['what'], x['old_count'], x['new_count'],
                                                         ', '.join(x['old_at']) or '-', ', '.join(x['new_at']) or '-'))
    more(L, h['changes'], len(cut(h['changes'], maxn)), '     ')
    add('')
    add('G5 sections before and after: words, sentences, quoted values')
    add('   %-50s %16s   %14s   %14s' % ('section (with its subsections)', 'words', 'sentences', 'quoted values'))
    for r in G['sections']:
        o, nw = r['old'], r['new']

        def pair(k):
            return '%s -> %s%s' % (o[k] if o else '-', nw[k] if nw else 'gone',
                                   ' *' if o and nw and o[k] != nw[k] else '  ')
        add('   %-50s %16s   %14s   %14s' % (clip(r['title'], 50), pair(0), pair(1), pair(2)))
    add('')
    add('G6 SENTENCES THAT CHANGED, MOVED, WERE CUT, JOINED, DELETED OR ADDED, by section of OLD')
    add('   Sentences are paired by their words, so a reordered paragraph shows as moves. OLD stands above NEW;')
    add('   "edits" lists the words that differ. Formulas are shown as the checker read them.')
    sec = None
    entries = G['sentences']['entries']
    for e in cut(entries, maxn):
        if e['section'] != sec:
            sec = e['section']
            add('')
            add('  [%s]' % sec)
        label = e['kind'] + (', moved' if e['moved'] == 'moved' else
                             ', moved to [%s]' % clip(e['new_section'], 40) if e['moved'] else '')
        first = True
        for x in e['old_text']:
            add('    %-22s OLD %s  %s' % (label if first else '', x['at'], x['text']))
            first = False
        for x in e['new_text']:
            add('    %-22s NEW %s  %s' % (label if first else '', x['at'], x['text']))
            first = False
        if e.get('edits'):
            add('    %-22s edits: %s' % ('', '; '.join(e['edits'])))
    more(L, entries, len(cut(entries, maxn)))
    add('')
    return L


# ----------------------------------------------------------------------------------------
# driver
# ----------------------------------------------------------------------------------------
def split_report(text):
    """The textnum report cut into its head and its sections A to D."""
    parts, cur, lines, i = {'head': []}, 'head', text.split('\n'), 0
    while i < len(lines):
        if (lines[i] == BAR and i + 2 < len(lines) and lines[i + 2] == BAR
                and re.match(r'[A-D]\. ', lines[i + 1])):
            cur = lines[i + 1][0]
            parts[cur] = [BAR, lines[i + 1], BAR]
            i += 3
            continue
        parts[cur].append(lines[i])
        i += 1
    return parts


def analyse(paths, top, scope):
    """Read one draft: textnum's document and results, the captions and the inventory."""
    UNKNOWN.clear()
    doc, defs = Doc(), dict(BUILTIN_DEFS)
    for path in paths:
        try:
            doc.add_root(path, defs)
        except Exception as e:                       # never a silent partial result
            sys.stderr.write('paper_check: failed while reading %s: %s: %s\n' % (path, type(e).__name__, e))
            raise
    res = measure(doc, top=max(0, top), scope=scope)
    caps = caption_records(doc, res['points_is_a_unit'])
    return {'doc': doc, 'res': res, 'caps': caps, 'inv': Inventory(doc)}


def main(argv=None):
    ap = argparse.ArgumentParser(
        description='Measure a LaTeX paper and list passages for a second look (quoted numbers, rhythm, '
                    'patterns, repeated frames, headline numbers, references), or compare two versions.')
    ap.add_argument('files', nargs='*', help='main .tex file (several files are read as one draft)')
    ap.add_argument('--json', action='store_true', help='print JSON instead of the text report')
    ap.add_argument('--top', type=int, default=10, help='number of densest paragraphs and captions to list in B')
    ap.add_argument('--scope', choices=('all', 'main'), default='all',
                    help='all: abstract, sections and appendices (default); main: sections only')
    ap.add_argument('--dump', action='store_true', help='print the sentences as read, with the values counted')
    ap.add_argument('--profile', choices=sorted(PROFILES), default='ml-method',
                    help='which corpus range is printed first in the summary (default ml-method)')
    ap.add_argument('--only', default='', metavar='LETTERS',
                    help='print only these sections, e.g. SE or B,F (S summary, A-D textnum, E, F, H; G with --diff)')
    ap.add_argument('--max-flags', type=int, default=None, metavar='N',
                    help='passages listed per kind of flag (default 12, and all in --diff; 0 = all)')
    ap.add_argument('--known', default='', metavar='A,B', help='acronyms that need no definition in this paper')
    ap.add_argument('--diff', nargs=2, metavar=('OLD_MAIN.tex', 'NEW_MAIN.tex'),
                    help='compare the inventories of two versions (section G); always exit code 0')
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except (AttributeError, ValueError):
            pass
    only = [c for c in args.only.upper() if c.isalpha()]
    bad = [c for c in only if c not in 'SABCDEFGH']
    if bad:
        ap.error('--only takes letters out of S A B C D E F G H, not %s' % ''.join(bad))
    if not args.files and not args.diff:
        ap.error('give a main .tex file, or --diff OLD_MAIN.tex NEW_MAIN.tex')
    for path in list(args.files) + list(args.diff or []):
        if not os.path.isfile(path):
            sys.stderr.write('paper_check: no such file: %s\n' % path)
            return 2
    maxn = 12 if args.max_flags is None else max(0, args.max_flags)
    maxg = 0 if args.max_flags is None else max(0, args.max_flags)          # --diff lists everything
    known = [k.strip() for k in args.known.split(',') if k.strip()]
    out, text = {}, []
    if args.files:
        b = analyse(args.files, args.top, args.scope)
        doc, res = b['doc'], b['res']
        if args.dump:
            sys.stdout.write(dump(doc))
            return 0
        E = section_e(doc, args.scope, b['caps'])
        F = section_f(doc, b['inv'], b['caps'])
        H = section_h(doc, b['inv'], b['caps'], known)
        S = summary(res, args.profile)
        S['flags'] = [{'kind': k, 'count': n} for k, n in flag_counts(E, F, H)]
        parts = split_report(report(res, args.top))
        res['tool'], res['textnum_version'], res['version'] = 'paper_check', VERSION, CHECK_VERSION
        res.update({'S': S, 'E': E, 'F': F, 'H': H})
        out = res
        text.append('paper_check %s (sections A to D: textnum %s)    scope: %s' % (
            CHECK_VERSION, VERSION, 'abstract + sections + appendices' if args.scope == 'all'
            else 'sections of the main text only'))
        text.append('files: ' + ', '.join(res['A']['files_read']))
        text.append('Counts of surface features and passages for a second look. Each count has known errors '
                    '(see README.md); read the examples.')
        text.append('')
        want = only or list('SABCDEFH')
        if 'S' in want:
            banner(text, 'S. SUMMARY   (profile: %s)' % args.profile)
            text.extend(summary_text(S, flag_counts(E, F, H)))
            text.append('')
        for c in 'ABCD':
            if c in want:
                text.extend(parts.get(c, []))
        while text and text[-1] == '':
            text.pop()
        text.append('')
        if 'E' in want:
            text.extend(text_e(E, maxn))
        if 'F' in want:
            text.extend(text_f(F, maxn))
        if 'H' in want:
            text.extend(text_h(H, maxn))
        if only:
            out = {k: v for k, v in res.items() if k not in 'SABCDEFH' or k in only}
    if args.diff:
        old = analyse([args.diff[0]], args.top, 'all')
        new = analyse([args.diff[1]], args.top, 'all')
        G = section_g(old, new, known)
        out['G'] = G
        if not args.files:
            out.update({'tool': 'paper_check', 'version': CHECK_VERSION, 'textnum_version': VERSION})
            text.append('paper_check %s --diff' % CHECK_VERSION)
            text.append('')
        if not only or 'G' in only or not args.files:
            text.extend(text_g(G, maxg))
    if args.json:
        json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
        sys.stdout.write('\n')
    else:
        sys.stdout.write('\n'.join(text).rstrip('\n') + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
