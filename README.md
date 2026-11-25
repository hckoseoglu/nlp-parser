# English CFG + CKY parser

CMPE 561 Application Project 2, Group 07.
A context-free grammar for simple English sentences with agreement checks, and a CKY parser for it.

You need Python 3. There is nothing to install.

## Parse a sentence

```
python3 check_grammar.py "She enjoys historical novels."
```

```
  She          PRP
  enjoys       VBZ
  historical   JJ
  novels       NNS
  ACCEPTED, 1 parse

  parse 1:
    [S
      [NP [PRP She]]
      [VP [VBZ enjoys] [NP [Nom [ADJP [JJ historical]] [Nom [NNS novels]]]]]]
```

A sentence that breaks a rule is rejected, and the failed checks are listed:

```
python3 check_grammar.py "She enjoy historical novels."
```

```
  REJECTED: no S covers the whole sentence
  failed checks, longest stretch of words first (the cause is usually among them):
    "She enjoy historical novels":  S -> NP VP  fails  VP.vform = fin  (base / fin)
    "She enjoy historical novels":  S -> NP VP  fails  NP.agr = VP.agr  (3sg / 1pl|1sg|2pl|2sg|3pl)
    ...
```

Each line is one way the parser tried to build the sentence and the check that stopped it. *enjoy* can be the bare form or the present tense, so there are two lines here. The second one is the cause: the rule `S -> NP VP` needs the subject and the verb phrase to agree; the subject is `3sg`, and the present-tense form *enjoy* goes with anything but `3sg`.

## For the demo

Type sentences one after another (empty line to stop):

```
python3 check_grammar.py -i
```

Add any of these to see more:

| Option | Shows |
|---|---|
| `--features` | the features of every word and phrase (number, verb form, ...) |
| `--table` | the CKY table, cell by cell, in the order it is filled |
| `--cnf` | the trees as the CNF grammar builds them, before they are converted back |
| `--all` | every tree, when a sentence has more than ten |

Example: `python3 check_grammar.py -i --features`

## If a word is not in the lexicon

The program says so:

```
  not in the lexicon: poems
```

To add a word, edit two files in `grammar/`.

**A noun** needs one line per form in `lexicon.txt`:

```
poem        NN    -
poems       NNS   poem+s
```

**A verb** needs its forms in `lexicon.txt`:

```
sleep       VB    sleep
sleep       VBP   sleep
sleeps      VBZ   sleep+s
slept       VBD   sleep+ed
slept       VBN   sleep+ed
sleeping    VBG   sleep+ing
```

and one line in `stems.txt` saying what may follow it:

```
sleep         V     frame=none
```

`frame=none` means nothing follows (*sleep*), `frame=NP` an object (*enjoy*), `frame=PP prep=to` a *to* phrase (*go*). Other verbs in `stems.txt` show the remaining patterns.

To see whether a word is already there: `grep "^poem" grammar/lexicon.txt`

## Run the tests

| Command | What it does |
|---|---|
| `python3 check_grammar.py` | 241 test sentences: the good ones must parse, the bad ones must be rejected |
| `python3 check_grammar.py --gold` | checks that the parser finds our hand-drawn trees for the ten sentences of the assignment |
| `python3 evaluate.py` | 100 good and 100 bad sentences, with results per kind of sentence and kind of error |
| `python3 evaluate.py data/heldout.txt` | the same report for any other sentence file |
| `python3 parseval.py` | compares the parser's trees with our hand-drawn trees for the ten sentences of the assignment: precision, recall, F1, cross-brackets |
| `python3 parseval.py data/gold_eval.md` | the same for ten further sentences |
| `python3 evaluate.py data/blind_eval.txt` and `python3 parseval.py data/blind_gold.md` | the independent test set: 40 good and 40 bad sentences with reference trees, written by a separate annotator who did not see the grammar |
| `python3 to_cnf.py` | converts the grammar to Chomsky Normal Form (also done automatically on every run) |

## What is where

| Path | Contents |
|---|---|
| `grammar/grammar.txt` | the grammar: rules with their agreement checks |
| `grammar/features.md` | the features and what each check does |
| `grammar/lexicon.txt` | the word forms with Penn Treebank tags |
| `grammar/stems.txt` | what belongs to a word in all its forms (verb complements, mass nouns, ...) |
| `grammar/tags.txt` | what follows from a tag (`NNS` is plural, `VBD` is past, ...) |
| `grammar/grammar_cnf.txt` | the grammar in Chomsky Normal Form; generated, do not edit |
| `to_cnf.py` | conversion to Chomsky Normal Form |
| `cky.py` | the CKY parsing algorithm |
| `rules.py`, `lexicon.py`, `features.py`, `paths.py` | reading the grammar and the lexicon |
| `check_grammar.py`, `evaluate.py`, `parseval.py` | the commands above |
| `data/` | example sentences with trees, the checklist of constructions, test sentences |
| `report/` | notes for the progress report |

## What the grammar covers

Statements, yes-no questions, questions with *when / where / why / how* and with *who / which* as subject, commands, negation, auxiliaries and modals.

It checks: subject–verb agreement, determiner–noun agreement, the verb form after an auxiliary, the complements and preposition a verb requires, tense against time words (*yesterday*, *tomorrow*), pronoun case, reflexive pronouns.

Not covered: sub-clauses, the passive, and questions about the object (*What did you buy?*).
