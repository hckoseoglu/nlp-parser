# Progress report – working notes

Raw material for the progress report (due 01.12.2026). These are facts, decisions and sources per step, **not report text**: the report itself has to be written by the group in its own words.

## Step 1 – Hand annotation of the example sentences

Artifact: `data/sentences.md`

**What was done**

- All 16 sentences of the assignment (10 well-formed, 6 ill-formed) were tagged with Penn Treebank POS tags, with a `stem + suffix` analysis for inflected words.
- A target parse tree was drawn for each well-formed sentence (bracketed notation).
- For each ill-formed sentence: the type of violation, the rule where the parse should fail, and the check that fails.
- From the trees: a first rule inventory (33 distinct patterns, 29 after merging the verb tags), a lexicon seed (about 70 word forms) and the list of features the agreement design needs.

**Provenance of the annotation (must be stated honestly in the acknowledgment)**

- The tags and trees in `data/sentences.md` were drafted by Claude from its own knowledge of English syntax and Penn Treebank conventions, shaped by the rule templates of the slides. No parser, tagger or treebank lookup was used. A script only checked the form (balanced brackets, words and tags match the sentence), not the linguistic correctness.
- They are therefore proposals: the group has to review them and be able to defend each tree. Ways to review: match every bracket against the slide rule cited for it; apply the constituency tests of Slide09 pp. 4–5 (does the group of words appear as a unit elsewhere, can it be moved as a block); compare with the Penn Treebank examples on Slide09 p. 65.
- Known judgment calls: tag of *far*; *for my friend* as adjunct vs. complement; attachment choices in S1, S4, S5, S7.

**Why this step first** (motivation worth stating in the report)

- A set of parsed sentences implicitly defines a grammar: collect the rules that appear in the trees (Slide09 p. 64). This makes the grammar data-driven instead of invented top-down.
- The same trees are the gold standard needed later for evaluation (SLP2 §14.7).
- The ill-formed sentences act as negative test cases; each one justifies one feature.

**Decisions and their reasons**

| Decision | Reason | Source |
|---|---|---|
| POS tags are the preterminals; phrase labels `S NP Nom VP PP ADJP ADVP WHADVP` | PTB tagset is mandatory; phrase labels follow the course grammar plus PTB labels where the slides have none | Slide07 pp. 27–30; Slide09 |
| No split categories, no function tags (time NP is a plain `NP`) | Avoid rule proliferation; distinctions are carried by features checked during parsing | Slide09 pp. 46–49, 55–57 |
| Complements are sisters of the verb; adjuncts are adjoined with `VP → VP X` | Complements are selected by the verb (subcategorization), adjuncts are optional and can repeat; flat rules would need one rule per combination | Slide09 pp. 38, 50–52, 67; SLP2 Ch. 13 L1 grammar |
| Wh-adverb question as `S → WHADVP Aux NP VP` | The slide rule uses `Wh-NP`, but *when* is an adverb | Slide09 p. 23 |
| Irregular forms get regular-looking analyses (`went → go + ed`) | The assignment allows assuming the analyzer's output | Assignment text |
| Punctuation left out of the trees | Not relevant for constituent structure / evaluation | – |

**Observations worth reporting**

- The PTB verb tags (`VB VBZ VBP VBD VBG VBN`) already encode the verb form, so part of the morphological information the parser needs comes for free with the tagset.
- Subject–verb agreement needs person as well as number (`I buys`: both singular).
- The tense/time restriction (`will ... yesterday`) is not in the course material; it is our own extension and needs two features, because the time adverbial can attach to a VP that has no tense yet.
- Four of the ten sentences are structurally ambiguous under the grammar (PP attachment in S1, S5, S7; coordination scope in S4). Ambiguity is expected from a CFG; the evaluation has to say how it is handled.
- Blocking `I went in the school` forces `go` to have no intransitive frame; cost: `I went yesterday` is rejected too.

**Open points (to be settled in the grammar design step)**

See the list at the end of `data/sentences.md`: binarization for CKY, ambiguity in evaluation, passive, `go` frames, tag of `far`.

**Sources to cite for this step**

- Course slides: Slide07 (POS, Penn Treebank tagset), Slide09 (Grammars and Syntax).- Jurafsky & Martin, *Speech and Language Processing*, 2nd ed.: Ch. 5 (tagset), Ch. 12 (grammar of English), Ch. 13 (L1 grammar), Ch. 15 (features).
- Penn Treebank tagset (Marcus et al., 1993).

## Step 2 – Grammar design: strategy and scope

Artifact: `data/coverage.md`

**Strategy (how the grammar is built)**

- Two layers, as in the textbook: a plain CFG skeleton first, then constraints attached to the rules (SLP2 §15.3). Milestone: after the skeleton all 16 example sentences parse, including the ill-formed ones; after the constraints only the 10 well-formed ones.
- Rules come from three sources: (1) the example sentences fix which constructions are in scope, (2) the course material gives the general form of each construction (e.g. our single `S → MD NP VP` is an instance of `S → Aux NP VP`, Slide09 p. 20), (3) our own test sentences expose gaps.
- The grammar is written in a readable form with rules of any length (`VP → V NP PP`), identical in shape to the gold trees. CKY needs Chomsky Normal Form (SLP2 §12.5, §13.4.1), so a conversion step binarizes long rules automatically before parsing (as `X1 → Aux NP` in SLP2 Fig. 13.8) and the generated nodes are removed from the output trees afterwards (SLP2 §13.4.1, "CKY in practice"). Reasons: the grammar stays understandable and is the same object in the report, the gold trees and the parser; binarization becomes a documented component of the system rather than a manual step. Single-child rules are kept and handled by the parser itself (same section). Adjuncts use rules of the form `VP → VP PP` (Chomsky-adjunction, §12.5); this is a linguistic choice, not part of the conversion.
- An earlier idea, writing the rules binary by hand, was dropped: the worry was that constraints attached to a three-child rule get lost when the rule is split. Solution: the intermediate entry remembers the children collected so far and the constraints are checked when the rule is complete.
- Constraints are added one phenomenon at a time, each motivated by one of the ill-formed sentences. Features are flat atomic values, so a check is a comparison, not full unification (SLP2 §15.4 not needed).

**Why a checklist before the rules**

- The ten examples alone give only 29 rule patterns and miss obvious variants (no *did*-question, no positive imperative, no third-person subject). The demo tests unseen sentences from our vocabulary, so scope has to be defined by constructions, not by sentences.
- A grammar can fail in two directions: reject good sentences (under-generation) or accept bad ones (over-generation, Slide09 p. 45). The checklist has test sentences for both.
- Negative sentences are minimal pairs: one difference from a good sentence, so each tests exactly one check.

**What the checklist contains**

- 42 constructions / checks in five groups: sentence types, noun phrase, verb phrase, auxiliaries and verb forms, agreement.
- Tiers: Must (directly exemplified), Should (natural generalization), Could (if time allows), Out.
- 135 test sentences: 82 that must parse, 53 that must be rejected; 112 distinct word forms.

**Scope decisions and reasons** (target confirmed: Must + Should + Could are all in scope)

| Left out | Reason |
|---|---|
| Sub-clauses (relative, *that*-clauses, infinitive complements) | excluded by the assignment |
| Wh-questions on an object (*What did you buy?*) | missing object = long-distance dependency (SLP2 §15.3.4); not exemplified |
| Passive | not exemplified; interferes with rejecting `* I was read the book` |
| VP / sentence coordination, possessive *'s*, fronted adjuncts, comparatives | not exemplified; outside "simple SVO sentences" |

**Observations worth reporting**

- Tense/time check: present tense with a future time expression is grammatical (*I am going tomorrow*), so the check is a compatibility table, not simple equality.
- Pronoun case (*She helped me* / `* Her helped me`) is an agreement type not in the assignment's list (which is "not exhaustive"); cheap to add.
- Coordinated subjects are plural (*My mother and my father enjoy*), so coordination has to set the number feature rather than copy it from a head.

**Sources to cite for this step**

- Slide09 pp. 17–23 (sentence types), 24–37 (NP), 38–42 (VP, auxiliaries, coordination), 43–57 (agreement, subcategorization).
- SLP2 §12.3, §12.5, §13.4.1, §15.3.

### Grammar creation procedure (the method we follow)

**Inputs**

- The 10 gold trees and 6 ill-formed sentences (`data/sentences.md`).
- The coverage checklist: 42 constructions / checks, 82 sentences that must parse, 53 that must be rejected (`data/coverage.md`).
- The rule templates of the course material (Slide09; SLP2 Ch. 12, 15).

**Phase 1 – Skeleton: a plain CFG without any checks**

For each construction of the checklist, in the order sentence types → noun phrase → verb phrase → auxiliaries:

1. Bracket its must-parse sentences, using the gold trees as models.
2. Read the rules off the brackets (parent → children). If an existing rule already covers the construction, add nothing. Otherwise add the most general form given by the slides / book and note the source.
3. Write the rule in readable form (any number of children), with the checklist ID and one example phrase next to it.
4. Verify: every must-parse sentence of the construction can be derived. Every must-reject sentence that can also be derived goes on an over-generation list.

Exit condition: all 82 must-parse sentences are derivable. At this point the ill-formed sentences are derivable too; that is expected (over-generation, Slide09 p. 45) and the list from step 4 is the work plan for phase 2.

Worked example of steps 1–3, construction A3 (*Did you help my mother?*):

- Step 1, bracket: `[S [VBD Did] [NP [PRP you]] [VP [VB help] [NP [PRP$ my] [Nom [NN mother]]]]]`. Models: the question shape comes from example S6 (*Will you attend ...*), the phrase *my mother* from S3.
- Step 2, read off: each bracket is one rule. `NP → PRP`, `VP → VB NP`, `NP → PRP$ Nom`, `Nom → NN` already exist from the example trees. Only `S → VBD NP VP` is new, and it differs from the existing `S → MD NP VP` only in the first slot. The general form in the course material is `S → Aux NP VP` (Slide09 p. 20), so both are replaced by one rule, `S → V NP VP`.
- Step 3, write: `S → V NP VP   # A2, A3, A5  "Did | you | help my mother"  (Slide09 p. 20)`.
- Result: a whole new construction cost one rule, and that rule also covers questions with *does*, *can*, *is*, ... that we never bracketed.

**Phase 2 – Constraints: one phenomenon at a time**

Order: number and person agreement → verb form after an auxiliary → verb complements and preposition choice → bare nouns, time nouns, tense vs. time → pronoun case. For each phenomenon:

1. Decide the feature, its possible values, and which words carry it in the lexicon.
2. Attach a check (`=`) to the rule where the two parts that must agree meet (e.g. subject and verb phrase meet in `S → NP VP`).
3. Add pass-up statements (`←`) to the rules in between, so the feature travels from the word up to that rule. The feature is normally taken from the head child (SLP2 §15.3.2).
4. Verify again: the must-reject sentences of this phenomenon now fail, and no must-parse sentence was broken.

Exit condition: all 53 must-reject sentences fail and all 82 must-parse sentences still succeed.

**Phase 3 – Lexicon**

- Closed classes as complete as possible (SLP2 §5.1 lists them); open classes: enough words, each verb with all its forms (bare, -s, past, -ing, participle).
- Every entry: word form, Penn Treebank tag, `stem + suffix` analysis, feature values; verbs also get their complement frames.

**Phase 4 – Conversion for the parser (done by the program, not by hand)**

- Rules with more than two children are binarized automatically before CKY; generated nodes are removed from the output trees.

**How verification is done**

- A plain CKY recognizer (SLP2 Fig. 13.10, no features) is written early so that the skeleton can be tested mechanically on the 135 sentences instead of by hand.

### Decisions taken in discussion (25.11.2026)

- **Scope target:** all three tiers (Must + Should + Could).
- **No separate `Aux` symbol.** The slides write the question rule as `S → Aux NP VP` (Slide09 p. 20), but the Penn Treebank tagset has no auxiliary tag: only modals have their own tag (`MD`); *do*, *be*, *have* get ordinary verb tags (`were/VBD reported/VBN`, Slide07 p. 29). (Universal Dependencies does have an `AUX` tag; it is a different tagset.) Our solution: a lexical feature `aux = yes`, checked by the question and negation rules. What must follow an auxiliary (bare stem / -ing / participle) is treated like the complement requirement of an ordinary verb, as suggested in SLP2 §12.3.6. Consistent with the general decision "checks instead of extra symbols".
- **`V` is a shorthand** in the grammar file for any verb tag (`MD VB VBP VBZ VBD VBG VBN`), so a rule is not written seven times; it is not a node in the trees.
- **Lexical ambiguity is allowed:** e.g. *did* has an auxiliary entry and a main-verb entry; CKY keeps both.
- **Tagset facts:** Penn Treebank has 45 tags (36 word tags + 9 punctuation / symbol tags; Slide07 p. 27). The grammar uses about 22 of the word tags: `NN NNS NNP PRP PRP$ MD VB VBD VBG VBN VBP VBZ DT CD JJ RB RBS IN TO CC WDT WP WRB`. Unused ones belong to constructions left out of scope (`POS`, `JJR`, `RBR`, `RP`, `EX`, ...).

## Step 3 – Phase 1 done: skeleton grammar and grammar checker

Artifacts: `grammar/grammar.txt`, `grammar/lexicon.txt`, `data/tests.txt`, `check_grammar.py`

**What was done**

- The skeleton grammar was derived by walking the checklist (procedure of Step 2, phase 1): 46 rules as written, 142 after the `V` shorthand is expanded to the seven verb tags.
- Phrase symbols: `S NP Nom VP PP ADJP ADVP WHNP WHADVP`. Word-level symbols: 23 Penn Treebank tags.
- Every rule carries a comment with the checklist items it serves, an example and its source.
- A first lexicon: 149 word forms, 173 entries (a form with several tags has several entries, e.g. *read* is `VB`, `VBP`, `VBD`, `VBN`), each with tag and `stem+suffix` analysis. Every verb has all its forms.
- The test set as a file: 139 sentences = the 16 examples of the assignment + 123 checklist sentences; 86 must parse, 53 must be rejected.
- A grammar checker in Python (`check_grammar.py`): reads grammar and lexicon, expands the shorthand, binarizes long rules automatically, and runs a plain CKY recognizer (SLP2 Fig. 13.10) that answers accept / reject. Modes: run the whole test set, check one sentence, interactive, and a check that the hand-drawn trees use only rules of the grammar.

**Results (25.11.2026)**

| Check | Result |
|---|---|
| Sentences that must parse | 86 of 86 accepted |
| Hand-drawn trees S1–S10 licensed by the grammar (every local tree is a rule, every word/tag is in the lexicon) | 10 of 10 |
| Sentences that must be rejected | 3 of 53 rejected, 50 accepted |

- The phase 1 exit condition is met (all good sentences parse). The 50 accepted bad sentences are the expected over-generation and form the work plan for phase 2.
- The 3 bad sentences already rejected need no feature, they have no rule at all: `When you did come here?`, `I bought a novel beautiful.`, `I bought a very present.`

**Over-generation list, grouped by the check that is missing** (IDs from `data/tests.txt`)

| Missing check | Count | Sentences |
|---|---|---|
| Subject–verb / subject–auxiliary agreement (person, number) | 13 | X1, A3.4, A4.3, A7.4, B8.3, D2.4, D3.3, D5.3, E1.3–E1.6, E2.2 |
| Verb form required by an auxiliary | 11 | X5, A2.2, A3.5, A5.2, A6.3, A9.2, D1.3, D1.4, D3.4, D5.4, D6.2 |
| Determiner / number word vs. noun number | 7 | X2, B2.3–B2.6, B10.3, B12.2 |
| Verb complements and preposition choice | 7 | X4, X6, C1.3, C2.2, C3.4, C5.2, C6.4 |
| Tense vs. time expression | 4 | X3, E4.4, E4.5, E4.6 |
| Singular count noun without determiner | 2 | B4.3, B4.4 |
| Imperative needs the bare verb form | 2 | A8.4, A8.5 |
| Pronoun case | 2 | B1.3, B1.4 |
| Only time nouns as noun-phrase modifiers | 1 | B11.4 |
| *not* is not an ordinary adverb | 1 | A9.3 |

**How the checker itself was verified**

- A second, independent recognizer (naive fixpoint computation over the original, unbinarized rules; throwaway script, not in the repo) was compared with the CKY recognizer on 4278 strings: the 139 test sentences, shuffled versions of them and 4000 random word sequences. No disagreement. This confirms that automatic binarization and the handling of one-child rules do not change the language of the grammar.

**Design points that came up**

- **Spurious ambiguity.** With both `Nom → JJ Nom` and `ADJP → JJ` / `Nom → ADJP Nom`, every single adjective had two parses that mean the same. Fix: every adjective sits in an `ADJP` (as the `AP` of Slide09 p. 28 / SLP2 §12.3.3). The gold trees S2, S4, S10 were updated accordingly.
- **Questions with *be* as main verb** (*Is the school far?*) do not fit `S → Aux NP VP`, because what follows the subject is not a verb phrase. Three rules were added: `S → V NP NP | V NP ADJP | V NP PP`.
- **Negation** follows the flat Penn Treebank shape `VP → V RB VP` (gold tree S10) and needs three more rules for *be* (`was not far`, `is not a fruit`, `is not in our village`).
- **Binarization in the checker**: `A → B C D` becomes `<B+C> → B C` and `A → <B+C> D`; rules that start with the same children share the generated symbol. One-child rules are not removed; the recognizer follows them while filling the table.
- **IDs:** the ill-formed examples were renamed from B1–B6 to X1–X6, because B is also the noun-phrase group of the checklist.

**Known gaps / open points**

- `Where is the school?` (wh-adverb + *be*) is rejected; it is not in the checklist. Decide whether to add it.
- `helped my mother with dinner` has two analyses (PP as complement of *help*, or as a free modifier). Still true after phase 2 unless handled; matters for evaluation.
- Programming language: Python was used for the checker because no decision had been made; confirm.

**Sources to cite for this step**

- SLP2 §13.4.1 and Fig. 13.10 (CKY recognition, conversion to CNF, unit productions), §12.5 (binary branching, Chomsky-adjunction), §12.3.3 (adjective phrases).
- Slide09 pp. 17–42 for the individual rules (page per rule in `grammar/grammar.txt`).

### Addendum to Step 3 (25.11.2026): checklist item A10 added

- Trying the checker by hand showed that `Where is the school?` was rejected: a wh-adverb question whose verb is *be* has no verb phrase after the subject, so `S → WHADVP V NP VP` (A6) does not fit. It was not in the checklist, but it is a natural sentence for the demo.
- Added checklist item **A10** (wh-adverb question with *be* as main verb, tier Should), one rule `S → WHADVP V NP`, and four test sentences (`Where is the school?`, `How is your mother?`, `* Where are the school?`, `* Where the school is?`).
- This is the procedure working as intended: a sentence we expected to parse did not, which pointed to a missing rule (source 3 of the strategy: our own test sentences expose gaps).
- Numbers after the change: 47 rules as written; checklist 43 items with 139 sentences (84 must parse, 55 must be rejected); test file 143 sentences (88 + 55). Checker result: 88 of 88 good sentences accepted; 4 of 55 bad ones rejected, 51 accepted (the new one, `Where are the school?`, joins the subject–verb agreement group, now 14). All 10 gold trees still licensed.
- Still not covered: a wh-adverb question with *be* plus a predicate (`Why is the school far?`).

### Addendum to Step 3 (25.11.2026): the checker now outputs parse trees

**Concept: recognizer vs. parser**

- A CKY *recognizer* stores in each table cell only which symbols span that stretch of words; it can say accept / reject but not how. A CKY *parser* additionally stores, for every symbol in a cell, how it was built: which rule, which split point, which two smaller entries (backpointers). SLP2 §13.4.1 ("CKY Parsing") describes exactly this change, and adds that the same symbol must be allowed several times in a cell, once per way of building it. So the trees do not come for free from the recognizer; the table has to remember more.
- Reading the trees: start at `S` in the cell that covers the whole sentence and follow the backpointers down. Several ways to build an entry = several trees (ambiguity).

**What was implemented in `check_grammar.py`**

- Each cell maps a symbol to the list of ways it was built. Three kinds of way: a tag over a word; a one-child rule from another symbol over the same span; a two-child rule with its split point.
- Trees are read back recursively from the backpointers. Symbols generated by the automatic binarization are not shown: their children are moved up to the parent, which restores the rule as written in the grammar file (SLP2 §13.4.1, "CKY in practice").
- One-child rules are followed step by step (so the chain `NP → Nom → NN` appears in the tree); the grammar loader stops with an error if one-child rules form a loop.
- Output for a single sentence: tags per word, verdict, number of parses, the trees in bracketed form (first 10; `--all` for every tree).
- `--gold` is now stronger: each hand-drawn tree must be one of the trees the parser finds for its sentence.

**Results**

- All 10 hand-drawn trees are found by the parser (each is 1 of N parses, see below).
- Checks on the tree output over the 143 test sentences: every tree has exactly the words of the sentence, uses only rules of the grammar, contains no generated symbol, and no sentence gets the same tree twice. The independent recognizer still agrees on 4282 strings.

**Observation: the skeleton is highly ambiguous** (number of parses per example sentence)

| S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 6 | 12 | 12 | 7 | 6 | 12 | 3 | 4 | 28 |

Only 8 of the 88 good test sentences have a single parse; the maximum is 30. Three different causes, worth separating in the report:

1. **Word-form ambiguity**: *bought* is `VBD` or `VBN`, *come* is `VB`, `VBP` or `VBN`. `Did you come?` has 3 parses that differ only in the tag of *come*. Disappears with the verb-form checks.
2. **Missing complement checks**: without them a verb can take anything, e.g. *bought* as a verb with no object and `a present` attached as if it were a time modifier, or `a present ... yesterday` as two objects. Disappears with the subcategorization checks.
3. **Real structural ambiguity**: `for my friend` attached to the verb or to `present`. Stays after phase 2; this is the attachment ambiguity of SLP2 §13.2.

Expectation to verify after phase 2: the number of parses per sentence should drop to the real ambiguity only (S1: 2 or 3). The parse count is therefore a second measure of how well the constraints work, next to accept / reject.

## Step 4 – Phase 2 method: how the features and checks are derived

(Method only; results are added per group of checks as they are done.)

### Where the feature values of a word come from

The assignment says no morphological processing has to be implemented: a morphological analyzer and disambiguator is assumed to run before the parser and to deliver the analysis (`friends → friend + s`) "and some morphological features". In our system the **lexicon plays the role of that analyzer's output**: it is a lookup table from a word form to its analysis and features. Nothing is computed from the spelling of a word.

A word's features have three sources:

| Source | What it gives | Examples |
|---|---|---|
| The suffix / the Penn Treebank tag (form-level: what a morphological analyzer outputs) | number of a noun, form of a verb, tense | `novel+s`, `NNS` → plural; `buy+s`, `VBZ` → present, 3rd person singular; `watch+ed`, `VBD` → past; `go+ing`, `VBG` → -ing form; `VBN` → past participle |
| The stem (word-level: true for every form of the word, not visible in any suffix) | which complements a verb takes, which preposition it selects, auxiliary or not, count / mass noun, time noun | `go, goes, went, going, gone` all require a *to*-phrase; `music` is a mass noun; `yesterday` is a time noun referring to the past |
| Listed for the individual word (closed-class words, irregular) | person, number and case of pronouns; number of determiners | `I`: 1st person, singular, subject form; `this`: singular |

Consequence for the lexicon design (proposal): two tables instead of one.

- **Stems**: one entry per stem with its word-level features (`go`: verb, complement = *to*-phrase).
- **Word forms**: one entry per form with tag and analysis (`went  VBD  go+ed`).

When the lexicon is loaded, a word form gets the features of its tag/suffix plus the features of its stem. This is where the `stem + suffix` analysis is actually used: `went → go + ed` tells the program to take the complement requirement from `go` and the tense from `ed`. Advantage: the complement frame of a verb is written once, not once per form (five to six forms per verb).

Notes:

- Passive is out of scope, so no "passive" feature exists. The past participle is simply the verb form `VBN`, needed after *have*.
- Disambiguation: the assignment allows assuming that the disambiguator has already chosen one analysis per word. We do not need that assumption: the lexicon lists every analysis of a form (*read*: `VB`, `VBP`, `VBD`, `VBN`) and the checks of the grammar keep only the analyses that fit the sentence.

### Procedure for deriving one group of checks

Input: the over-generation list of Step 3 (bad sentences the skeleton accepts, grouped by missing check) and the minimal pairs of the checklist.

For each group, in the order subject–verb agreement → verb form after an auxiliary → determiner vs. noun → verb complements and prepositions → tense vs. time → the small ones:

1. **Take a minimal pair.** One accepted and one rejected sentence that differ in one word (`She enjoys novels` / `* She enjoy novels`).
2. **Find the two words in conflict** (here `she` and `enjoy`) and name the property that clashes as a feature with a fixed set of values (`person`: 1, 2, 3; `number`: sg, pl).
3. **Decide the source of the feature** for each kind of word: tag/suffix, stem, or listed (table above).
4. **Find the meeting point.** Parse the good sentence and take the lowest node of the tree that contains both words. The rule at that node is where the check (`=`) is attached. For subject and verb this is `S → NP VP`.
5. **Build the path up.** For every rule between each of the two words and the meeting point, add a pass-up statement (`←`) that copies the feature from the head child to the parent (head features, SLP2 §15.3.2; heads, Slide09 pp. 69–71). Example: verb → `VP` through `VP → V NP`.
6. **Decide what "unspecified" means.** Some words do not fix a value (`the` goes with singular and plural; a past-tense verb goes with any subject). An unspecified value is compatible with everything; a check fails only when both sides have a value and the values differ. For checks that are not equality (tense vs. time) write an explicit compatibility table.
7. **Fill in the lexicon** for all words carrying the feature.
8. **Verify**, in this order: (a) every bad sentence of the group is now rejected; (b) every good sentence of the whole test set is still accepted; (c) the number of parses of the good sentences went down but not to zero.
9. **Record**: the check under its rule in `grammar/grammar.txt`, the feature in the feature table, numbers before / after in these notes.

Exit condition of phase 2: all 55 bad sentences rejected, all 88 good sentences accepted, and the parses that remain for a good sentence differ only by real structural ambiguity.

Sources: Slide09 pp. 43–49 (agreement with feature constraints), 50–57 (subcategorization with features), 69–71 (heads); SLP2 §15.3 (feature structures in the grammar), §15.3.1–15.3.3; the assignment text for the assumed morphological analyzer.

### Clarification (25.11.2026): the lexicon has two jobs

- **Job 1 – stand in for the morphological analyzer.** Word form → stem + suffix + morphological features (number, person, tense, verb form). This is the part the assignment lets us assume. In the two-table layout this is the word-forms table.
- **Job 2 – be the dictionary of the grammar.** A CFG consists of constituent rules and lexical rules (Slide09 p. 6); the lexicon holds, per word, its part of speech and its syntactic properties. "*go* needs a *to*-phrase" is not morphology: no analyzer could read it off the form *went*. It is subcategorization, a property of the verb, and the course material stores it in the lexicon: `find: Verb, subcat: verb-NP, verb-NP-NP` / `disappear: Verb, subcat: verb-empty` (Slide09 p. 57); SLP2 §15.3.3 ("associating ... SUBCAT ... with each of the verbs in the lexicon"). In the two-table layout this is the stems table.
- Why it cannot live in the rules: `I went the school` and `I attended the school` have the same tags and the same structure; they differ only in which verb is used. The only alternatives are per-verb information in the lexicon or one verb category per complement pattern (`Verb-with-NP-complement`, Slide09 p. 55), which is the rule proliferation we decided to avoid.
- The stem delivered by the morphological analysis is the link between the two jobs: `went → go + ed` says which dictionary entry (`go`) applies.

### Worked example (25.11.2026): how the complement requirement of a verb is used during parsing

Same mechanism as agreement: the lexicon supplies feature values, rules pass them up (`←`), and a rule checks them (`=`) at the moment CKY tries to apply it. If the check fails, the phrase is not put into the table, so nothing above it can be built. (Feature names below are provisional until the feature table is fixed.)

```
PP → TO NP | IN NP
    PP.prep ← the preposition            # "to the school" gets prep = to

VP → V PP
    V.frame = PP                         # the verb accepts a preposition phrase
    V.prep  = PP.prep                    # ... headed by the preposition it asks for

VP → V
    V.frame = none                       # the verb can stand without a complement
```

Lexicon: stem `go`: frame = PP, prep = to. Form `went`: `go+ed`, so it inherits both.

- `I went to the school`: `to the school` becomes a PP with prep = to. At `VP → V PP`: frame PP = PP, prep to = to. The VP is built, then `S → NP VP`. Accepted.
- `* I went in the school`: the PP has prep = in. At `VP → V PP`: to ≠ in, no VP. The other route, `went` alone as a VP (`VP → V`) with `in the school` added as a modifier (`VP → VP PP`), fails at `VP → V` because `go` has no "none" frame. No VP at all, so no S. Rejected.
- `* I went the school`: `VP → V NP` requires frame = NP; `go` does not have it. Rejected.
- Difference to agreement: agreement compares the same feature on two sister phrases (number of subject and of verb phrase); here the verb states what it wants beside it and the rule compares that wish with what is actually there (Slide09 pp. 56–57).

## Step 5 – Phase 2 done: features and agreement checks, implemented and tested

Artifacts: `grammar/grammar.txt` (rules + constraints), `grammar/features.md` (feature table), `grammar/tags.txt`, `grammar/stems.txt`, `grammar/lexicon.txt` (three-part lexicon), `check_grammar.py` (parser with feature checks), `data/tests.txt`, `data/heldout.txt`

**What was done**

- 12 features defined (table in `grammar/features.md`): `agr`, `case`, `bare`, `temporal`, `time`, `vform`, `vpform`, `aux`, `frame`, `prep`, `adv`, `mod`.
- The 48 rules now carry 105 checks (`=` / `!=`) and 44 pass-up statements (`<-`), written under each rule in the slides' notation, each with a comment naming its group.
- The lexicon was split in three parts: features from the tag (`tags.txt`, the morphological part), features of the stem (`stems.txt`, the dictionary part), word forms with tag and `stem+suffix` analysis (`lexicon.txt`). 150 word forms, 186 lexical entries.
- The parser applies the checks while it fills the CKY table: a rule produces an entry only if all its checks hold for the features of its children.
- Constructions added during this step: *be* + place adverb (`The school is here`, `They were not here`, `Is your mother here?`; three rules), found missing by the held-out test.

**Design decisions and reasons**

| Decision | Reason |
|---|---|
| A feature value is a set of alternatives; a missing feature is "not specified"; a check succeeds if the two sides share a value and narrows both to the shared values | *was* goes with 1sg and 3sg, *you* is 2sg or 2pl, *the* fits any number. With single values these words would need several lexicon entries, and every extra entry gives an extra identical-looking parse. This is unification (SLP2 §15.2) restricted to flat values |
| One feature `agr` with six values (1sg ... 3pl) instead of separate person and number | The same feature then serves subject–verb agreement (needs person) and determiner–noun agreement (needs number); corresponds to the AGREEMENT bundle of SLP2 §15.3.1 |
| Tense and time expressions share one feature, `time` | The check becomes an ordinary compatibility check, no special table: past verb = `past`, present verb = `pres|fut`, *will* = `fut`, *yesterday* = `past`, *tomorrow* = `fut`, *tonight* unspecified. A time noun attached to a bare verb phrase passes its `time` up, so `will [help my father yesterday]` clashes at the auxiliary |
| Auxiliaries are verbs with frame `VP` and a `vpform` (the form they demand) | One mechanism for auxiliaries and for ordinary complements (SLP2 §12.3.6); no `Aux` symbol |
| A second constraint operator `!=` | Needed to say "a phrase the verb asks for is not also a free modifier"; removes equivalent double analyses |
| `LHS <- child` copies all features of the head child | Head features (SLP2 §15.3.2): one line instead of one line per feature |
| Because "not specified" passes every check, a feature that must be `yes` somewhere is `no` by default (set through the tag) | Otherwise `NP.temporal = yes` would accept every noun |
| Binarization with constraints: the generated intermediate entry only collects the feature bundles of the children seen so far; the checks run when the last child of the written rule arrives | The grammar stays in its readable form; checks that involve the first and the last child of a long rule are not lost |

**Results on the test set** (150 sentences: 91 must parse, 59 must be rejected)

| Checks switched on (cumulative) | Good accepted | Bad rejected | Parses of the 91 good sentences | Good sentences with exactly one parse |
|---|---|---|---|---|
| none (skeleton) | 91 | 4 | 690 | 8 |
| + subject–verb | 91 | 13 | 689 | 8 |
| + verb form, auxiliary | 91 | 28 | 323 | 10 |
| + determiner–noun | 91 | 34 | 323 | 10 |
| + complements, prepositions | 91 | 43 | 151 | 56 |
| + tense vs. time | 91 | 47 | 151 | 56 |
| + case, bare noun, time noun, adverb kind | 91 | 59 | 128 | 67 |
| + ambiguity checks | 91 | 59 | 103 | 83 |

- Final: 91 of 91 good sentences accepted, 59 of 59 bad sentences rejected. All six ill-formed examples of the assignment are rejected by the intended check:

| Example | Rule where it fails | Failed check |
|---|---|---|
| `* I buys a gift for my friend.` | `S → NP VP` | `NP.agr = VP.agr` (1sg / 3sg) |
| `* I read a historical novels.` | `NP → DT Nom` | `DT.agr = Nom.agr` (3sg / 3pl) |
| `* I will help my father yesterday.` | `VP → V VP` | `V.time = VP_1.time` (fut / past) |
| `* I went the school.` | `VP → V NP` | `V.frame = NP` (PP / NP) |
| `* I was read the book.` | `VP → V VP` | `V.vpform = VP_1.vform` (ing / base) |
| `* I went in the school.` | `VP → V PP` | `V.prep = PP.prep` (to / in) |

- All 10 hand-drawn trees are still found by the parser. Parses per example: S1 2, S2 1, S3 2, S4 3, S5 1, S6 1, S7 2, S8 1, S9 1, S10 1 (before the checks: 12, 6, 12, 12, 7, 6, 12, 3, 4, 28).
- The 8 good sentences that keep more than one parse are real ambiguities: a preposition phrase attaching to the verb or to the noun before it (S1, S3, S7, ...), and the scope of *national* / *our* in S4.

**Held-out test** (`data/heldout.txt`: 64 new sentences written after the grammar was finished, 30 good and 34 bad)

- First run: 63 could be judged (one contains a word form missing from the lexicon, *fruits*). 59 of 63 correct. All 33 bad sentences were rejected. 4 good sentences were rejected: `The school is here.`, `They were not here.`, `Where did they go yesterday?`, `Who are your friends?`
- The first two led to the *be* + place adverb rules; after adding them 61 of 63 are correct. The other two are listed as limitations below. Since the set was used for this fix it is no longer strictly held-out.

**How the implementation was verified**

- With all constraints removed, the new parser agrees with the independent naive recognizer on 3300 strings (tests, shuffled tests, random word sequences): the table filling, binarization and one-child rules are right.
- On the same strings, nothing is accepted with constraints that is rejected without them (constraints can only remove parses).
- Every tree output for the test set has the words of the sentence, uses only rules of the grammar, shows no generated symbol, and no sentence gets the same tree twice.
- For every bad test sentence the failed checks were listed and read by hand (the table above for the six examples).

**Tools added to the checker**

- `--features` prints the features of every word reading and of every phrase in the tree.
- For a rejected sentence the checker lists the failed checks that covered the longest stretch of words. This is a heuristic: checks failed by an irrelevant reading of a word (e.g. *helped* as a participle) are listed too.

**Known limitations** (each verified by running the sentence)

| Behaviour | Why |
|---|---|
| `I went yesterday.` and `Where did they go?` are rejected | *go* always requires its *to* phrase; this is the price of rejecting `* I went in the school` (otherwise *in the school* would be accepted as a place modifier) |
| `Who are your friends?` is rejected | *who* is 3rd person singular so that `* Who enjoy novels?` fails; in questions with *be* the verb agrees with the noun phrase after it |
| `My mother or my father enjoys novels.` is rejected (with *enjoy* it is accepted) | every coordination is plural; correct for *and* only |
| `Why is the school far?`, `Do you not listen to music?` are rejected | constructions not in the checklist |
| `Is Ali your friends?` is accepted | no number check between subject and the noun phrase after *be* |
| `I enjoy novels tomorrow.` is accepted | present tense is compatible with future time (needed for `I am going tomorrow`) |
| `The school was far to our village.` and `I came here summer.` are accepted | any preposition phrase can be a modifier; *summer* is both a bare noun and a time noun |
| Wh-questions on an object, passive, sub-clauses | out of scope (Step 2) |
| Small vocabulary; some plural forms missing (*fruits*) | phase 3 |

**Concepts for the report**

- Unification as intersection of value sets; under-specification.
- Head features: a phrase takes its features from its head child.
- Agreement (two phrases share a feature) vs. subcategorization (the verb states what it wants next to it) are the same mechanism.
- Constraints remove over-generation and, as a side effect, most of the ambiguity: 690 → 103 parses for the 91 good sentences. What is left is structural ambiguity (SLP2 §13.2).

**Sources to cite for this step**

- Slide09 pp. 43–49 (agreement with feature constraints), pp. 50–57 (subcategorization), p. 40 (auxiliaries), p. 65 (attachment of modifiers in the Penn Treebank), pp. 69–71 (heads).
- SLP2 §15.2 (unification), §15.3.1–15.3.3 (agreement, head features, subcategorization), §12.3.6 (auxiliaries), §13.2 (ambiguity), §13.4.1 (CKY).

## Step 6 – The programs: conversion to Chomsky Normal Form and the CKY parser

Artifacts: `to_cnf.py`, `cky.py`, `rules.py`, `lexicon.py`, `features.py`, `paths.py`, `check_grammar.py`, `grammar/grammar_cnf.txt` (generated)

**What was done**

- The single test script was replaced by a small set of readable modules. The parsing algorithm is now the plain textbook CKY loop over a grammar in Chomsky Normal Form, and the conversion to CNF is a separate program. Both explain their algorithm in comments.
- Design change: until now, rules with one child (`NP → Nom`) were left in the grammar and followed inside the parser. Now the conversion removes them, as the textbook's CNF conversion does, so the parser only ever sees rules of the form `A → B C` and `A → word`.

| File | Role |
|---|---|
| `grammar/grammar.txt` | the grammar as written by us (input) |
| `to_cnf.py` | converts it to CNF, writes `grammar/grammar_cnf.txt` |
| `cky.py` | CKY parser: fills the table, reads the trees, converts them back |
| `rules.py` | reads rules and constraints; applies the constraints of a rule to feature bundles |
| `lexicon.py` | builds the lexicon from `tags.txt`, `stems.txt`, `lexicon.txt` |
| `features.py`, `paths.py` | feature bundles; file locations |
| `check_grammar.py` | command line: test set, single sentence, CKY table, CNF trees, gold trees |

Pipeline: `grammar.txt` → `to_cnf.py` → `grammar_cnf.txt` → `cky.py` (+ lexicon) → CKY table → CNF trees → trees of the original grammar.

### Algorithm 1: conversion to Chomsky Normal Form (SLP2 §12.5, §13.4.1)

CNF: every rule is `A → B C` (two non-terminals) or `A → w` (one word). CKY needs it because it always combines exactly two neighbouring pieces.

The textbook conversion has three steps. What each means for our grammar:

1. *Rules mixing words and non-terminals.* Nothing to do: words occur only in the lexicon. Tags are non-terminals; the lexicon holds their rules (`NN → school`).
2. *Unit productions* (`A → B`, one non-terminal child) are removed: for every non-unit rule `B → γ` and every chain of unit productions leading from `B` up to `A`, add `A → γ`.
   - `Nom → ADJP Nom` with the chain `NP → Nom` gives the extra rule `NP → ADJP Nom`.
   - Lexical rules too: `NN → school` with the chain `Nom → N`, `NP → Nom` gives `Nom → school` and `NP → school`. Written compactly as `Nom → [NN]`, `NP → [NN]`: "any word the lexicon tags NN".
3. *Rules with more than two children* are cut from the left with new symbols: `VP → VBD NP PP` becomes `<VBD+NP> → VBD NP` and `VP → <VBD+NP> PP`.

```
function TO-CNF(rules) returns cnf-rules
    units  ← the rules with exactly one child
    longer ← all other rules
    tags   ← symbols that occur as a child but never as a parent

    for each tag t                                   # step 2, lexical rules
        for each chain c of unit productions going up from t
            add  TOP(c) → [t]          remembering c

    for each rule r in longer
        for each chain c in {empty chain} ∪ chains going up from PARENT(r)      # step 2
            left ← first child of r                                             # step 3
            for each further child x of r, except the last
                g ← the symbol <left + x>
                add  g → left x        (a generated symbol; added once)
                left ← g
            add  (TOP(c), or PARENT(r) if c is empty) → left LAST-CHILD(r)
                                       remembering r and c
    return cnf-rules
```

**Keeping the feature constraints.** Each CNF rule remembers the grammar rule(s) it stands for: `NP → ADJP Nom` stands for `Nom → ADJP Nom`, then `NP → Nom`. The parser applies their constraints in that order, each to the result of the one before. A generated symbol has no constraints; it collects the feature bundles of the children seen so far, and the constraints of the long rule are applied when its last child arrives. So no constraint has to be rewritten by the conversion.

**Size of the grammar at each stage**

| Stage | Rules |
|---|---|
| As written (`grammar.txt`) | 48 |
| Shorthands `V`, `N`, `P` replaced by tags | 170: 17 unit productions, 101 with more than two children, 52 already binary |
| CNF (`grammar_cnf.txt`) | 299: 244 binary rules, 31 generated symbols, 24 lexical rules (plus the lexicon's own tag → word rules) |

One skeleton can occur twice with different origins: `S → <VBD+NP> PP` once from the question rule `S → V NP PP` and once from `VP → V NP PP` followed by `S → VP` (a command). They are separate CNF rules with different constraints and give different trees.

### Algorithm 2: CKY parsing with feature checks (SLP2 §13.4.1, Fig. 13.10; §15.5)

- Gaps between the words are numbered 0 … n; `[i,j]` is the stretch of words between gap i and gap j. The table has one cell per stretch; cell `[i,j]` holds every phrase that can be built over that stretch.
- Short stretches first (dynamic programming). A one-word stretch is looked up in the lexicon. A longer stretch must split into two parts at some gap k, because every CNF rule has two children; both parts are shorter and already done. For every B in `[i,k]` and C in `[k,j]`, each rule `A → B C` puts an A into `[i,j]`.
- Filling order: column by column (j = 1 … n), inside a column from the bottom up (i = j−2 … 0). Then `[i,k]` (earlier column) and `[k,j]` (lower in the same column) are always ready.
- Accepted if S is in cell `[0,n]`.

```
function CKY-PARSE(words, lexicon, grammar) returns table
    for j ← 1 to LENGTH(words)
        for each reading (tag, features) of words[j] in lexicon
            add (tag, features) to table[j-1, j]              backpointer: the word
            for each lexical rule A → [tag] in grammar
                f ← APPLY(rule, features)
                if f ≠ fail: add (A, f) to table[j-1, j]      backpointer: the word, the rule
        for i ← j-2 downto 0
            for k ← i+1 to j-1
                for each (B, fB) in table[i, k] and (C, fC) in table[k, j]
                    for each rule A → B C in grammar
                        f ← APPLY(rule, fB, fC)
                        if f ≠ fail: add (A, f) to table[i, j]    backpointer: rule, k, (B, fB), (C, fC)
    return table

function APPLY(rule, bundles) returns the parent's features or fail
    for each grammar rule g the CNF rule stands for, in order
        for each check of g:    fail if the two values share nothing; otherwise narrow both to the shared values
        bundles ← the bundle built by the pass-up statements of g
    return bundles
```

What is added to the textbook algorithm:

1. **Features.** A table entry is a symbol with its feature bundle, e.g. (NP, agr=3sg). A rule produces an entry only if the constraints hold. This is where the agreement checks happen: during parsing, not afterwards.
2. **Backpointers.** Each entry keeps the list of ways it was built (rule, split point, the two entries). Following them down from S in `[0,n]` gives the trees; an entry built in several ways gives several trees.
3. **Back to the original grammar.** The table yields CNF trees. Each is converted back: generated symbols are removed (their children move up) and the removed unit productions are put back as levels (`NP → [NN]` becomes `[NP [Nom [NN school]]]`). SLP2 §13.4.1, "CKY in practice".

Cost: about n²/2 cells, up to n split points each: time grows with n³ times the number of rules, although a sentence can have exponentially many trees; every sub-phrase is built once and shared.

**Worked example** (`python3 check_grammar.py --table "She enjoys historical novels."`), cells in the order they are filled:

| Cell | Words | Contents |
|---|---|---|
| [0,1] | She | PRP, NP |
| [1,2] | enjoys | VBZ |
| [0,2] | She enjoys | – |
| [2,3] | historical | JJ, ADJP |
| [1,3] | enjoys historical | – |
| [0,3] | She enjoys historical | – |
| [3,4] | novels | NNS, Nom, NP |
| [2,4] | historical novels | Nom, NP |
| [1,4] | enjoys historical novels | VP, `<VBZ+NP>` |
| [0,4] | She enjoys historical novels | S |

- `[0,1]`: the lexicon gives PRP; the lexical rule `NP → [PRP]` adds NP.
- `[3,4]`: NNS from the lexicon; `Nom → [NNS]` and `NP → [NNS]` (a plural noun can stand alone).
- `[2,4]`: split at 3: ADJP + Nom gives Nom, and NP through `NP → ADJP Nom`.
- `[1,4]`: split at 2: VBZ + NP gives VP (the verb's frame allows an NP). `<VBZ+NP>` is the unused first half of a longer rule such as `VP → V NP PP`.
- `[0,4]`: split at 1: NP + VP gives S; the check `NP.agr = VP.agr` compares 3sg with 3sg.
- With `She enjoy ...` the last step fails and `[0,4]` stays empty: rejected.

CNF tree vs. converted tree for `I helped my mother with dinner` (`--cnf`):

```
CNF:        [S [NP I] [VP [<VBD+NP> [VBD helped] [NP [PRP$ my] [Nom mother]]] [PP [IN with] [NP dinner]]]]
converted:  [S [NP [PRP I]] [VP [VBD helped] [NP [PRP$ my] [Nom [NN mother]]] [PP [IN with] [NP [Nom [NN dinner]]]]]]
```

**Verification of the new programs**

- Same results as before the rewrite: 91 of 91 good sentences accepted, 59 of 59 bad rejected, all 10 hand-drawn trees found, same parse counts.
- Compared with the previous implementation (which followed unit productions inside the parser) on 4642 strings (test and held-out sentences, shuffled and one-word-changed versions, 4000 random word sequences): identical sets of trees including the features on every node, for every string.
- The converted grammar is in CNF: all 299 rules are `A → B C` or `A → [tag]`; no unit production is left. The CNF file read back gives the same rule set. Every CNF tree is strictly binary, and each has exactly one converted tree.
- With all constraints removed the parser agrees with an independent naive recognizer on 3300 strings.

**Sources to cite for this step**

- SLP2 §12.5 (normal forms), §13.4.1 (conversion to CNF, CKY recognition and parsing, Fig. 13.10, "CKY in practice"), §15.5 (parsing with unification constraints).

## Step 7 – Plan: where the lexicon entries come from (confirmed by the group, carried out in Step 8)

Question: how to choose the words of the lexicon in a way that can be justified and cited.

| Part of the lexicon | Proposed source | Citation |
|---|---|---|
| Closed classes: prepositions, conjunctions, pronouns, modals | The lists of SLP2 §5.1 (Fig. 5.1, 5.3, 5.4, 5.5), also shown in Slide07; they come from the CELEX dictionary with frequencies from the 16-million-word COBUILD corpus | Jurafsky & Martin (SLP2); Baayen, Piepenbrock & Gulikers (1995), CELEX |
| Closed classes: determiners, numbers, question words; and the tag of every word | Penn Treebank tagging guidelines | Santorini (1990); Marcus, Santorini & Marcinkiewicz (1993) |
| Open classes, core | All words of the assignment's example sentences | assignment text |
| Open classes, extension | The most frequent nouns, verbs, adjectives, adverbs of a published frequency list, e.g. the New General Service List (2,809 words, from a 273-million-word part of the Cambridge English Corpus, free under CC BY-SA 4.0) | Browne, Culligan & Phillips (2013); alternative: Leech, Rayson & Wilson (2001), BNC |
| Verb frames, mass / count nouns | Frame types from Slide09 p. 52 and SLP2 Fig. 12.6; values assigned by hand and checked in a learner's dictionary (verb patterns, countable / uncountable). The standard resources named in SLP2 §15.3.3 (COMLEX, FrameNet) are cited as background; COMLEX is licensed through the LDC | Macleod, Grishman & Meyers (1998) |

Selection criteria to state in the report:

- Closed-class words are kept if they are in current use (non-zero COBUILD frequency in the textbook figures: drops *o'er*, *ere*, *nigh*) and usable in the constructions we cover (drops subordinating conjunctions: no sub-clauses; particles: no phrasal verbs; contracted modals such as *can't*: no contractions).
- Open-class words are taken by frequency rank, a fixed number per word class, so the choice is not arbitrary.
- All inflected forms of a chosen word are entered (plural; -s, past, -ing, participle), since the lexicon stands in for the morphological analyzer.

Rule for citing: a source is cited only for what was actually taken from it or checked against it. Entries drafted by the AI tool have to be checked against the cited list / dictionary by the group before the citation is used.

## Step 8 – Phase 3 done: the lexicon is complete

Artifacts: `grammar/lexicon.txt`, `grammar/stems.txt`, `grammar/tags.txt`, `grammar/grammar.txt` (3 small changes), `data/coverage.md`, `data/tests.txt`, `data/heldout.txt`

**Sources actually used** (the plan of Step 7, carried out)

| Source | What was taken from it | Words |
|---|---|---|
| SLP2 §5.1, Fig. 5.1 (prepositions), 5.3 (conjunctions), 5.4 (pronouns), 5.5 (modals), from the CELEX dictionary (Baayen et al., 1995) | which closed-class words exist | 31 prepositions + *to*, 20 personal and reflexive pronouns, 7 possessives, 11 indefinite pronouns, 8 question-word entries, 8 modals, 2 conjunctions, numbers |
| Penn Treebank tagging guidelines (Santorini, 1990) | the words tagged as determiner (`DT`) | 17 determiners |
| New General Service List 1.2 (Browne, Culligan & Phillips, 2013), file `NGSL_12_stats.csv` downloaded 25.11.2026 from newgeneralservicelist.com, licence CC BY-SA 4.0 | which open-class words to include, by frequency rank; also prepositions and adverbs missing from the textbook figure, and the modal *could* | 60 nouns (ranks 49–257), 40 verbs (ranks 30–192), 30 adjectives (ranks 54–290), 15 adverbs, 26 prepositions; also 2 extra time nouns outside the first 60 (*morning* 434, *evening* 679), and it is given as the source of 8 words we already used in test sentences (*there, very, often, many, today, tomorrow, ...*): 181 words in total |
| The assignment's sentences and our test sentences | the vocabulary we started from | 42 words |
| Own additions | proper nouns | 9 |

The rank of each NGSL word is written next to it in `grammar/lexicon.txt`, so the selection can be checked. The NGSL files themselves are not in the repository.

**What we did ourselves** (neither source provides it)

- The Penn Treebank tag of every word and the decision which word class an NGSL headword belongs to (the list has no parts of speech). A headword used as noun and verb (*work*, *change*, *report*) was put in one class only, the one we judged primary.
- All inflected forms with `stem+suffix` analysis: plurals, and five forms per verb. The inflected forms were checked against the NGSL file of word forms (`NGSL_12_lemmatized_for_research.csv`); the only form it does not list is *lives* as the plural of *life*, which is correct English.
- All feature values: complement frames and prepositions of the verbs, mass / count, time nouns, agreement of determiners. **These are our own judgments (drafted by the AI tool) and still have to be checked against a dictionary before a dictionary is cited for them.**

**Selection rules** (to state in the report)

- Closed classes from the textbook figure: kept if the COBUILD frequency in the figure is at least 100 (drops *sans*, *circa*, *o'er*, ...) and if the word fits our constructions. Dropped for scope: *than* (comparatives), subordinating conjunctions (no sub-clauses), clause-joining conjunctions such as *but*, particles, contracted modals (*can't*), absolute possessives (*mine*), *need / ought / dare* as modals.
- Open classes from the NGSL: walk the list in rank order and take the first 60 nouns, 40 verbs, 30 adjectives and 15 adverbs not already in the lexicon. Skipped: *let* (its complement is a clause, outside our grammar).
- A verb gets only the frames our grammar covers. *say*, *know*, *think* also take clauses in English; here they have their noun-phrase / preposition-phrase frames only.
- Every chosen word gets all its forms.

**Size of the lexicon**

| | Before | After |
|---|---|---|
| Word forms | 150 | 592 |
| Entries (form + tag reading) | 186 | 707 |
| Verb stems (without modals) | 13 | 53 |
| Stem entries with features | 59 | 161 |

By tag: NN 97, NNS 78, NNP 9, verb forms 332 (55–56 per verb tag), MD 9, JJ 36, RB 23, RBS 1, IN 57, TO 1, DT 17, PRP 20, PRP$ 7, CD 10, CC 2, WP 2, WDT 2, WRB 4.

**Changes to the grammar that the new words required** (49 rules, 108 checks, 46 pass-ups, 13 features; CNF: 244 binary rules, 31 generated symbols, 25 lexical rules)

- New rule `NP → DT` with the check `DT.pro = yes`: *this*, *these*, *some*, *both* can be a noun phrase alone (`This is my friend`); *the*, *every* cannot. New feature `pro`. Checklist item B13.
- *last* and *next*: `last night`, `next year` need no determiner and fix the time (past / future). Two additions to `Nom → ADJP Nom`: the check `ADJP.time = Nom_1.time` and the pass-up `Nom.bare <- ADJP.bare`. Now `* I will come last night` is rejected by the same time check as `yesterday`.
- Ambiguity check `NP_1.pro != yes` in `VP → V NP NP`, so `bought these novels` is one object.
- The meaning of a pass-up was made precise: `LHS.f <- A.g` sets the parent's feature only if the child has it.
- *go* also allows a place adverb (`We went there`, `I went home`).
- Verbs like *seem*, *become*, *feel*, *look* use the existing `VP → V ADJP` rule (`The school seems far`), so no new rule was needed for them.

**Results**

- Test set, now 228 sentences (139 must parse, 89 must be rejected; 78 new ones for the new vocabulary and constructions): 139 of 139 accepted, 89 of 89 rejected. 127 good sentences have one parse, 10 have two, 1 has three, 1 has five.
- All 10 hand-drawn trees are still found.
- Nothing that worked before broke: every old lexicon entry is unchanged except the determiners (new `pro` feature) and *go* (new frame).
- Second held-out round (60 new sentences using the new vocabulary, written after the expansion): 58 of 60 correct.
  - `What do you want?` rejected: a question on the object, which is out of scope (my mistake to include it, kept for honesty).
  - `* I met her next week.` accepted: not through the time modifier (that reading is rejected) but with `her next week` as the object, like `I met her last husband`. A real second analysis, caused by *her* being both `PRP` and `PRP$`.
- Verification of the programs repeated: tree validity (no problems), parser vs. independent recognizer without constraints (3456 strings, no disagreement).

**New limitations found by probing** (each verified by running it)

| Behaviour | Why |
|---|---|
| `Who is he?` rejected | a noun phrase after any verb must be in object form; after *be* English allows both |
| `Each of the students came.` rejected | a determiner standing alone cannot take an *of* phrase |
| `I am at school.` rejected (`at home` works) | *school* is not marked as usable without determiner |
| `There is a book.` rejected | no existential *there* |
| `I saw him yesterday morning.` rejected | no noun + noun compounds |
| `He put it there.` rejected | *put* asks for a preposition phrase, not a place adverb |
| `Next student came.`, `I well came.` accepted | *next* licenses a bare noun in general; adverbs are not restricted by position |
| `You must study every day.` has 2 parses | *every day* as modifier, or as the object of *study* |

**Judgment calls the group should review**

1. The frames of the 40 new verbs in `grammar/stems.txt`.
2. Which nouns are marked `bare=yes` (can stand without a determiner): *time, life, interest, home, money, business, information* and the earlier ones.
3. The class chosen for headwords that are both noun and verb.
4. The excluded words listed under "Selection rules".
5. The determiner list was written from memory of the Penn Treebank guidelines; compare it with the `DT` section of Santorini (1990) before citing. Likewise compare the pronoun, preposition and modal lists with the figures in SLP2 §5.1 (the PDF text of the figures was only partly readable by the tool).

**Sources to cite for this step**

- Jurafsky & Martin, SLP2 §5.1 (closed classes; Fig. 5.1, 5.3, 5.4, 5.5); Baayen, Piepenbrock & Gulikers (1995), CELEX.
- Santorini (1990), Part-of-speech tagging guidelines for the Penn Treebank Project.
- Browne, Culligan & Phillips (2013), The New General Service List, version 1.2, https://www.newgeneralservicelist.com/new-general-service-list

## Step 9 – Acceptance test on 100 good and 100 bad sentences

Artifacts: `evaluate.py`, `data/eval200.txt`

**What this test is, and what it is not**

- It checks the verdict of the parser: are good sentences accepted and bad ones rejected. It is an accept / reject test.
- It is not yet the evaluation the assignment asks for ("standard parser evaluation metrics" on about 10 sentences). That one compares the trees the parser outputs with hand-made reference trees (labeled precision and recall, SLP2 §14.7) and is still to be done.

**How the set was made**

- 200 sentences written by hand after the grammar and lexicon were finished, as a tester would: simple statements, questions, commands, built only from words of the lexicon.
- 100 good sentences in 8 categories (statements 24, *be* sentences 12, auxiliaries 12, negation 9, yes-no questions 12, wh-questions 13, commands 8, noun-phrase variety 10).
- 100 bad sentences, each with one error of a named kind, 13 kinds: agreement 15, determiner–noun 10, bare noun 5, verb form 12, negation 5, complement 12, preposition 3, case 10, time 8, word order 7, question formation 5, command 4, modifier 4.
- The set was fixed before the first run (first drafts had 104 and 114 sentences; they were cut to 100 and 100 before running, removing only sentences expected to pass). No sentence was removed or changed because of its result.
- Caveat for the report: the sentences were written by the same tool that wrote the grammar and knew its limits. Three good sentences that hit known limits were included on purpose because a tester would plausibly write them. An independent person writing the sentences would give a harder test.

**First run (the number to report)**

| | Accepted | Rejected |
|---|---|---|
| Good sentences (100) | 96 | 4 |
| Bad sentences (100) | 1 | 99 |

- Correct verdicts: 195 of 200 (98%). Good accepted 96%, bad rejected 99%.
- Of the 96 accepted good sentences, 87 have exactly one tree; none has more than two.
- All 13 kinds of error were caught completely except "preposition" (2 of 3).

**The five wrong verdicts**

| Sentence | Expected | Cause | Kind of problem |
|---|---|---|---|
| `She told me the reason.` | accept | *tell* had only the frames with an *about* phrase | lexicon gap; fixed (frames `NP`, `NP_NP` added) |
| `Where did you go yesterday?` | accept | *go* always requires a *to* phrase or place adverb; the question word stands for it | known design trade-off (Step 5) |
| `What did you buy?` | accept | question on the object | out of scope (Step 2) |
| `Who is she?` | accept | a noun phrase after a verb must be in object form; *be* should also allow the subject form | grammar gap, open |
| `* I listen at music.` | reject | *listen* may stand alone, and *at music* is then accepted as a free modifier like *at home* | cannot be decided by syntax alone |

**After the one lexicon fix**: 196 of 200 (good 97 of 100, bad 99 of 100). The regression set (228 sentences) and the 10 gold trees still pass. Since the fix came from this set, the first-run figures are the honest ones.

**Observation**

- All four remaining errors on good sentences are questions with a question word or a missing complement. Rejection of bad sentences is the strong side of the grammar (99%); the weak side is coverage of question types.

## Step 10 – Parser evaluation: the metrics and what can be cited (plan)

### The standard metrics (SLP2 §14.7; Black et al., 1991)

The PARSEVAL measures compare the tree the parser outputs (hypothesis) with a hand-made reference tree (gold) for the same sentence. A constituent is a labeled stretch of words, e.g. `NP` over words 2–4. A constituent of the hypothesis is **correct** if the gold tree has a constituent with the same start, the same end and the same label.

- **Labeled precision** = correct constituents / all constituents in the hypothesis tree. (How much of what the parser built is right.)
- **Labeled recall** = correct constituents / all constituents in the gold tree. (How much of the right structure the parser found.)
- **F1** = 2·P·R / (P + R), one number for both.
- **Cross-brackets** = number of hypothesis constituents that cross a gold constituent, i.e. gold has `((A B) C)` and the hypothesis `(A (B C))`.
- Often also reported: **exact match**, the share of sentences whose tree is completely right. SLP2 explains why constituents are preferred: a tree with one wrong constituent and a tree that is mostly wrong both count as "not exact".
- Reference implementation: `evalb` (Sekine & Collins, 1997). Tag-level nodes are normally not counted.

Worked example with our sentence S1, `I bought a present for my friend yesterday`. Gold: `for my friend` attached to the verb. Hypothesis: the parser's other tree, `for my friend` attached to `present`.

| | Constituents (label, words from–to) |
|---|---|
| Gold (12) | S 0–8, NP 0–1, VP 1–8, VP 1–7, **VP 1–4**, **NP 2–4**, Nom 3–4, PP 4–7, NP 5–7, Nom 6–7, NP 7–8, Nom 7–8 |
| Hypothesis (12) | S 0–8, NP 0–1, VP 1–8, VP 1–7, **NP 2–7**, **Nom 3–7**, Nom 3–4, PP 4–7, NP 5–7, Nom 6–7, NP 7–8, Nom 7–8 |

10 constituents are in both. Precision 10/12 = 83%, recall 10/12 = 83%, F1 = 83%. Cross-brackets: 2 (`NP 2–7` and `Nom 3–7` both cross the gold `VP 1–4`). Exact match: no.

### What an evaluation needs, and what exists

For these metrics every test sentence needs a reference tree **in the conventions of our grammar** (our `Nom` and `ADJP` levels, our attachment of modifiers) and must consist of **words in our lexicon**. No published treebank provides that: the Penn Treebank uses different conventions, a much larger vocabulary and mostly long sentences. So the reference trees have to be drawn by the group, which is also what the assignment describes (about 10 sentences).

| Need | What can be cited |
|---|---|
| The metrics | Black et al. (1991), the PARSEVAL proposal; SLP2 §14.7; `evalb` (Sekine & Collins, 1997) |
| The style of the reference trees | Marcus, Santorini & Marcinkiewicz (1993), Penn Treebank; our own conventions in `data/sentences.md` |
| Test sentences of the same structures | the web page the assignment took its ten sentences from (cited in the assignment text); more sentences of the same kind can be taken from it and translated |
| Testing with well-formed and ill-formed items per phenomenon (our accept / reject tests) | TSNLP, Lehmann et al. (1996, COLING): test suites organised by phenomenon with grammatical and ungrammatical items; BLiMP, Warstadt et al. (2020, TACL): 67 sets of 1000 minimal pairs, CC-BY, including subject–verb agreement, determiner–noun agreement and argument structure |

Notes on these sources:

- The assignment's source page (cokbilgi.com) refused the automatic download (HTTP 403); it has to be opened in a browser.
- BLiMP has the right sentence types (short, simple, one error per pair) but a different vocabulary. Checked on 8 of its sets (8000 pairs): only 25 pairs use nothing but words of our lexicon. Results on those 25:

| BLiMP set | Pairs | Good accepted | Bad rejected |
|---|---|---|---|
| Subject–verb agreement, irregular plurals | 7 | 7 | 7 |
| Determiner–noun agreement (2 sets) | 3 | 2 | 3 |
| Reflexive (anaphor) number agreement | 15 | 14 | 1 |

  - The two rejected good sentences use *question* as a verb; our lexicon has it only as a noun (one class per headword).
  - **Finding:** the grammar has no agreement check between a reflexive pronoun and the subject. `* The students have thought about itself` is accepted. This is an agreement type that neither the assignment's list nor our checklist had, found only by the external data.

### Open decisions for the evaluation

1. Which sentences: the assignment's own ten (reference trees exist, but the grammar was built on them, so the score says little) or a new set of 10–20 with trees drawn by a group member before the parser is run.
2. Ambiguity: the metrics compare one hypothesis tree with one gold tree, but the parser returns all trees. Either a fixed rule picks one, or two scores are reported (first tree, and best tree).
3. Whether to add reflexive agreement.

## Step 11 – Reflexive agreement added

Artifacts: `grammar/grammar.txt`, `grammar/stems.txt`, `grammar/features.md`, `data/coverage.md` (item E8), `data/tests.txt`

**Why**: the external BLiMP pairs (Step 10) showed that the grammar accepted `* The students have thought about itself`. A reflexive pronoun (*myself, yourself, himself, herself, itself, ourselves, yourselves, themselves*) has to agree with the subject of its sentence in person and number. This is an agreement type that the assignment's list ("not exhaustive") does not name.

**How it works**

The difficulty: the two words that must agree are far apart. The subject is outside the verb phrase, the reflexive can be deep inside it (`The students [have [thought [about themselves]]]`). So the information is carried up, as with the time of `yesterday`:

1. Lexicon: each reflexive has a new feature `refl` with the person and number it demands (`themselves`: `refl=3pl`).
2. Pass-up statements carry `refl` from the pronoun up to the verb phrase: `PP → P NP`, `Nom → Nom PP`, `VP → V NP`, `VP → V PP`, `VP → V VP` and the other verb-phrase rules (15 pass-up statements).
3. One check where the verb phrase meets the subject: `NP.agr = VP.refl` in `S → NP VP` and in the question rules. A verb phrase without a reflexive has no `refl`, so the check passes.
4. In a command the subject is the unspoken *you*: `S → VP` checks `VP.refl = 2sg|2pl` (`Help yourself.` / `* Help himself.`).
5. If a verb phrase contains two reflexives they must demand the same thing (three checks).

Example: `* The students talked about itself`. `itself` has `refl=3sg`; it travels through `PP → P NP` and `VP → V PP` to the verb phrase; at `S → NP VP` the subject has `agr=3pl`; 3pl and 3sg share nothing; no S.

Grammar now: 49 rules, 116 checks, 61 pass-up statements, 14 features.

**Results**

| Test | Before | After |
|---|---|---|
| BLiMP pairs, reflexive number agreement (15 pairs) | 15 of 30 sentences, 0 whole pairs | 29 of 30 sentences, 14 whole pairs |
| BLiMP pairs, all 25 | 34 of 50 sentences (68%), 9 whole pairs | 48 of 50 sentences (96%), 23 whole pairs |
| Regression set (now 241 sentences, 13 new for reflexives) | – | 145 of 145 good accepted, 96 of 96 bad rejected |
| 200-sentence evaluation set | 196 | 196 (unchanged) |
| Gold trees | 10 of 10 | 10 of 10 |

- The two BLiMP sentences still wrong use *question* as a verb, which our lexicon has only as a noun.
- Tree validity and the comparison with the independent recognizer were repeated without problems.

**Limitations of the reflexive check** (each verified)

| Behaviour | Why |
|---|---|
| `She helped himself.` accepted | only person and number are checked, not gender (BLiMP has a separate set for gender) |
| `I told her about herself.` rejected | the reflexive is always compared with the subject; English also lets it refer to the object |
| `Everyone helped themselves.` rejected | *everyone* is singular in our lexicon; English allows *themselves* here |
| `Who helped themselves?` rejected | *who* is singular in our lexicon |

**Concept for the report**: this is the first check between two words that are not neighbours in the tree and can be arbitrarily far apart. It works with the same two tools as everything else (pass up, then check where the paths meet), which is the point of feature passing in SLP2 §15.3.

## Step 12 – Evaluation with the standard parser metrics

Artifacts: `parseval.py`, `data/sentences.md` (reference trees S1–S10), `data/gold_eval.md` (reference trees for ten new sentences)

**What was measured**

The PARSEVAL measures of Step 10: labeled precision, labeled recall, F1, cross-brackets, plus exact match and tag accuracy. Totals are computed over all constituents of the set together, as the standard program `evalb` does. Tags are not counted as constituents.

**The reference trees**

| Set | Sentences | Constituents | How the trees were made |
|---|---|---|---|
| A | the ten well-formed sentences of the assignment | 97 | drawn in Step 1; the grammar was built from them |
| B | ten new sentences: every tenth good sentence of `eval200.txt` (P005, P015, ..., P095) | 66 | drawn by hand before the parser was run on these sentences |

**One tree against one tree.** The measures need a single parser tree, but the parser returns all trees and cannot rank them. Reported: the *first tree* returned (its position is an accident of rule order), and the *best tree*, the one closest to the reference (an upper bound that uses the reference to choose).

**Results**

| | Set A, first tree | Set A, best tree | Set B, first tree | Set B, best tree |
|---|---|---|---|---|
| Sentences with a tree | 10 of 10 | | 10 of 10 | |
| Labeled precision | 93.9% (92 of 98) | 100% | 97.0% (64 of 66) | 100% |
| Labeled recall | 94.8% (92 of 97) | 100% | 97.0% (64 of 66) | 100% |
| F1 | 94.4% | 100% | 97.0% | 100% |
| Cross-brackets per sentence | 0.50 | 0 | 0.20 | 0 |
| Exact match | 7 of 10 | 10 of 10 | 9 of 10 | 10 of 10 |
| Tag accuracy | 100% (70 of 70) | 100% | 100% (52 of 52) | 100% |

Both sets together, first tree: 156 of 164 parser constituents correct (95.1% precision), 156 of 163 reference constituents found (95.7% recall), exact match 16 of 20.

**Reading the results**

- For every one of the 20 sentences the reference tree is among the trees the parser finds (best tree 100%). The grammar can always produce the intended analysis.
- All errors of the first tree are cases where the sentence has two trees and the other one came first: S1 and S7 (preposition phrase attached to the noun instead of the verb), S3 (`with dinner` attached to `mother` instead of being a complement of *help*), P035 (`bad today` read as a noun phrase, the object of *feel*).
- So the remaining error is disambiguation, not coverage or agreement. Choosing between such trees needs knowledge the grammar does not have (which attachment is more plausible); statistical parsers do it with probabilities (SLP2 Ch. 14).
- Relation to the assignment's "60–70% success rate": if success means "the first tree is exactly the reference tree", set A is at 70% and set B at 90%; if it means constituent accuracy, 94–97%; if it means "the correct tree is produced", 100%. The definition should be confirmed with the instructor.

**Limits of this evaluation** (to state in the report)

- Set A was used to build the grammar, so its score is optimistic by construction.
- The reference trees of both sets were drawn by the AI tool that also wrote the grammar. For set B they were drawn before running the parser, but an annotator who did not write the grammar would be a stronger test. A group member should check every reference tree.
- 20 sentences and 163 constituents are a small sample.

**Verification of the script**: for S1 the two parser trees were scored by hand in Step 10 (10 of 12 correct with 2 crossing brackets; 12 of 12); the script gives the same numbers.

**Sources to cite**: Black et al. (1991); SLP2 §14.7; Sekine & Collins (1997) for `evalb`.

## Step 13 – Independent test set (written by a separate annotator)

Artifacts: `data/blind_eval.txt` (40 good + 40 bad sentences), `data/blind_gold.md` (reference trees for the 40 good ones)

**Why**: the sentences and reference trees of Steps 9 and 12 were written by the same AI tool that wrote the grammar. That is a bias: the author knows what the grammar handles. The group asked for a test set made without that knowledge.

**How it was made**

- A separate AI agent was started with a fresh context and one message. It was told to use no tools and no files, and it declared at the end that it used none. (The environment cannot technically block file access for such an agent; its usage record shows one tool call, which is consistent with handing back its report.)
- It was given: the assignment's description of the task (simple sentences, no sub-clauses, statements / commands / questions), the assignment's ten good and six bad example sentences, the vocabulary as word forms with Penn Treebank tags, and the bracketing guidelines with the ten example trees as models.
- It was not given: the grammar rules, the agreement checks, the features of the words (e.g. which verb takes which complement), the list of constructions the grammar does not cover, any project file, notes or report. It was told not to guess what the grammar covers and not to avoid a sentence whose structure the guidelines do not mention.
- It produced 40 well-formed sentences with hand-drawn trees (18 statements, 8 yes-no questions, 8 question-word questions, 6 commands) and 40 ill-formed sentences with one labelled error each (33 different labels).
- Only a format check was run on its output (brackets balanced, words of the tree = sentence, every word in the vocabulary with the tag used): no problems. The output was stored unchanged and then run once.
- Remaining dependence: the bracketing guidelines come from our grammar, so the annotator knew the shapes of our trees.

**Results, first and only run**

Accept / reject:

| | Accepted | Rejected |
|---|---|---|
| Good sentences (40) | 38 | 2 |
| Bad sentences (40) | 1 | 39 |

Correct verdicts 77 of 80 (96%).

Tree metrics (40 good sentences, 316 reference constituents):

| | First tree | Best tree |
|---|---|---|
| Labeled precision | 97.3% (289 of 297) | 99.3% (295 of 297) |
| Labeled recall | 91.5% (289 of 316) | 93.4% (295 of 316) |
| F1 | 94.3% | 96.2% |
| Cross-brackets per sentence | 0.17 | 0.03 |
| Exact match | 33 of 40 (82%) | 36 of 40 (90%) |
| Tag accuracy | 94.1% (239 of 254) | 94.1% |

**The errors**

| Sentence | What happened | Kind |
|---|---|---|
| `What did you buy for your mother?` | rejected | question on the object: out of scope |
| `The book was written by a young woman.` | rejected | passive: out of scope |
| `* Listen at your mother.` | accepted | *listen* can stand alone, so `at your mother` passes as a modifier (same weakness as `I listen at music`, Step 9) |
| `This house is too small for our family.` | parsed, but not as in the reference | reference: `for our family` belongs to the adjective phrase (`too small for ...`); our grammar only lets *far* and *different* take a preposition phrase, so it attaches the phrase to the verb phrase |
| `Do not go there tonight.` | parsed, one level differs | reference treats `there` as a modifier added to `go`; our grammar treats it as the required complement of *go* |
| `Everyone left the room after the meeting.`, `Mehmet has been studying history for two years.`, `Read this report before the meeting.` | correct tree found, but not returned first | two trees (preposition phrase on the verb or on the noun); the wrong one came first |

**Comparison with the sets written by the grammar's author**

| | Own sets (Steps 9, 12) | Independent set |
|---|---|---|
| Accept / reject | 97.5% (195 of 200, first run) | 96% (77 of 80) |
| F1, first tree | 94.4% and 97.0% | 94.3% |
| Exact match, first tree | 70% and 90% | 82% |
| Correct tree among the output | 100% | 90% |

- The independent set is harder where it matters: the correct tree was always available on our own sets, but only for 36 of 40 here. Two of the four misses are constructions we declared out of scope (passive, question on the object), which an outsider naturally writes; two are differences in analysis.
- The agreement checks held: 39 of 40 ill-formed sentences rejected, across 33 kinds of error written without knowledge of our checks.
- The tag accuracy below 100% comes only from the two rejected sentences (their 15 words have no tags).

**Use in the report**: this set is the one to report as the evaluation, since it is the least biased; the earlier sets are development and sanity checks. Any change to the grammar made because of this set must be reported as made after the evaluation.

## Step 14 – The progress report was written in the Google Doc

Artifact: Google Doc "Project 2 Progress Report" (body 10 pages, appendices 7 pages)

**What was done (26.11.2026)**

- At the group's request the AI tool wrote the full text of the report into the Google Doc, section by section, from these notes: Introduction, Scope, Method, Grammar, Agreement, Lexicon, Parser, Results, Acknowledgment, References, and Appendices A (grammar rules), B (feature table, tag features), C (lexicon by tag, verb frames).
- Style asked for by the group: short and simple sentences, plain words, no long explanations.
- The acknowledgment section follows `report/ai-usage-log.md` and states that the tool drafted the grammar, lexicon, programs, tests and the report text. The group has to check that it matches what they want to declare, and edit the text so that it is theirs.

**Decisions**

| Decision | Reason |
|---|---|
| The independent test set (Step 13) and the assignment's ten sentences are the reported evaluation; the 200-sentence set and the held-out sets are not in the report | space; the independent set is the least biased |
| Body in 10 pt, single line spacing, compact tables; the appendices start on a new page | the assignment limits the report to 5–10 pages; the body is exactly 10 pages, the appendices are extra |
| The CKY main loop pseudo-code, the rules of the small phrases (PP, ADJP, ...) and the long PARSEVAL definitions were cut from the body | same page limit; the rules are in Appendix A, the pseudo-code is in Step 6 of these notes for the system paper |
| Appendix A is `grammar.txt` without the header; seven long comments were shortened to fit the page | readability at 8 pt |
| Appendix C lists the words by tag and the verb frames, and links to the repository for the full `lexicon.txt` | 707 entries do not fit in a report |

**Corrections found while writing**

- The example "*I am going tomorrow*" (Steps 2 and 5, `features.md`) is rejected by the grammar, because *go* needs a *to* phrase. The right example for "present tense with a future time word" is *I am coming tomorrow* (accepted). `features.md` and the report use it now.
- "The ten examples have no third-person subject" (Step 2) is wrong (*Watermelon is ...*). The report says instead: no yes-no question with *did*, no positive command, no question with *who*.
- The checklist has 45 items in groups A–E (plus the vocabulary group V).

**Open points for the group**

- Read the whole report and change what is not in your words; check every number against these notes.
- Check the determiner list against Santorini (1990) and the closed-class lists against SLP2 §5.1 before the citations stay (Step 8, point 5).
- Add page numbers (Insert > Page numbers); the tool cannot do this.
- Export as PDF and send by e-mail before 01.12.2026 23:59.

**Changes after the group's review (29.11.2026)**

- The instructor gives no format for the progress report: "free style", 5–10 pages, PDF by e-mail (assignment text; nothing more in the syllabus). Only the system paper has a template.
- The group found the Grammar section too detailed. Decision: the body keeps the list of the 10 sentence rules (they show the three sentence types the assignment asks for); the lists of the noun phrase and verb phrase rules were replaced by a short description with a few example rules. All 49 rules stay in Appendix A. The body is now a little over 9 pages.
- How many test sentences per checklist item: no fixed number. At least one good sentence per item; a bad sentence, different in one point, wherever something can go wrong; more sentences for items with more variants. Counts in `data/tests.txt`: 1 to 13 per item, about 4 on average; 8 items have no bad sentence (A1, B3, B7, B9, C4, C7, C8, D4); E3, E5, E6, E7 are tested through the sentences of B2, B1, D1–D5, C1–C5. The 241 sentences: 171 from the checklist items (105 good, 66 bad), 16 from the assignment, 54 with the larger vocabulary (group V).
- Still open: the report sentence "Each item has well-formed sentences ... and ill-formed sentences ..." is too strong for the reason above ("Most items also have ill-formed sentences" would be right). The summary line of `data/coverage.md` says 237 test sentences; the test file has 241.
- Further cuts on 29.11.2026, at the group's request: the paragraphs "Verb complements" and "Tense and time" under Table 3 were shortened; the subsection "Known Limitations" (Table 6) was removed from the report, because the assignment does not ask for it. The limitations stay in these notes (Steps 5, 8, 9, 11, 13) for the system paper and the demo. The feature table in Appendix B is now Table 6. Body: 9 pages; 16 pages in total.
- Explained to the group: the three lexicon files, "first tree" and "best tree" scores, cross-brackets (5 in total on the assignment sentences: S1 2, S3 1, S7 2, all PP attachment).
- Later on 29.11.2026, at the group's request: the small text was raised to 11 pt (prose, lists, captions, table text); the code listings and the code cells of the tables stay at 9 pt, because longer lines would wrap. Appendices A–C (rule listing, feature table, lexicon lists) were replaced by one short appendix with links to the files in the GitHub repository; the assignment allows "appendices or links". The whole report is now 10 pages. The links point to the `main` branch, so the repository must be pushed after every change to the linked files (pushed on 29.11.2026).
- Title block of the report (29.11.2026): title, course and university, group number with the two names, all centered, as in the Project 1 report.
