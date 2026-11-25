#!/usr/bin/env python3
"""Evaluate the grammar on a file of good and bad sentences.

    python3 evaluate.py                   uses data/eval200.txt
    python3 evaluate.py data/tests.txt    any file in the same format
    python3 evaluate.py --trees           also show a tree for every bad sentence that was accepted

File format, one sentence per line, columns separated by tabs:

    id    +/*    [category]    sentence        + = good (must parse), * = bad (must be rejected)

A good sentence counts as correct if the parser finds at least one tree for
it, a bad sentence if the parser finds none. The script prints the totals,
the result per category, and every sentence that got the wrong verdict.
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

from check_grammar import Checker, one_line
from cky import split_words
from paths import CNF_FILE, GRAMMAR_FILE, ROOT

DEFAULT_FILE = ROOT / "data" / "eval200.txt"


def read_sentences(path):
    """Return a list of (id, expected, category, sentence)."""
    sentences = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        columns = line.split("\t")
        category = columns[2] if len(columns) == 4 else "-"
        sentences.append((columns[0], columns[1], category, columns[-1]))
    return sentences


def likely_reason(checker, sentence):
    """The failed check that covered the most words, as a hint why a sentence was rejected."""
    failures = []
    checker.table(sentence, failures)
    if not failures:
        return "no rule fits"
    (i, j), rule, check, a, b = min(failures, key=lambda failure: failure[0][0] - failure[0][1])
    words = split_words(sentence)
    return f"{rule}: {check} ({a} / {b}) over \"{' '.join(words[i:j])}\""


def main():
    parser = argparse.ArgumentParser(description="Evaluate the grammar on good and bad sentences.")
    parser.add_argument("file", nargs="?", type=Path, default=DEFAULT_FILE)
    parser.add_argument("--trees", action="store_true", help="show a tree for each accepted bad sentence")
    args = parser.parse_args()

    checker = Checker(GRAMMAR_FILE, CNF_FILE)
    sentences = read_sentences(args.file)

    unknown = [(test_id, sentence, checker.unknown_words(sentence))
               for test_id, _, _, sentence in sentences if checker.unknown_words(sentence)]
    if unknown:
        print("Sentences with words that are not in the lexicon (not evaluated):")
        for test_id, sentence, words in unknown:
            print(f"  {test_id:<6} {sentence}   [{', '.join(words)}]")
        print()
    skipped = {test_id for test_id, _, _ in unknown}

    # count[expected][accepted] and the same per category
    count = {"+": {True: 0, False: 0}, "*": {True: 0, False: 0}}
    by_category = defaultdict(lambda: [0, 0])          # (expected, category) -> [correct, total]
    good_rejected, bad_accepted = [], []
    parses_of_good = []
    for test_id, expected, category, sentence in sentences:
        if test_id in skipped:
            continue
        trees = checker.parses(sentence)
        accepted = bool(trees)
        count[expected][accepted] += 1
        correct = accepted == (expected == "+")
        by_category[(expected, category)][0] += correct
        by_category[(expected, category)][1] += 1
        if expected == "+" and accepted:
            parses_of_good.append(len(trees))
        if expected == "+" and not accepted:
            good_rejected.append((test_id, category, sentence))
        if expected == "*" and accepted:
            bad_accepted.append((test_id, category, sentence, trees))

    n_good = sum(count["+"].values())
    n_bad = sum(count["*"].values())
    correct = count["+"][True] + count["*"][False]
    print(f"{args.file.name}: {n_good} good and {n_bad} bad sentences\n")
    print("                  accepted   rejected")
    print(f"  good sentences  {count['+'][True]:8d}   {count['+'][False]:8d}")
    print(f"  bad sentences   {count['*'][True]:8d}   {count['*'][False]:8d}\n")
    if n_good:
        print(f"  good sentences accepted:  {count['+'][True]:3d} of {n_good}  ({100 * count['+'][True] / n_good:.0f}%)")
    if n_bad:
        print(f"  bad sentences rejected:   {count['*'][False]:3d} of {n_bad}  ({100 * count['*'][False] / n_bad:.0f}%)")
    if n_good + n_bad:
        print(f"  correct verdicts overall: {correct:3d} of {n_good + n_bad}  ({100 * correct / (n_good + n_bad):.0f}%)")
    if parses_of_good:
        one = sum(n == 1 for n in parses_of_good)
        print(f"  accepted good sentences with exactly one tree: {one} of {len(parses_of_good)}"
              f"  (most trees for one sentence: {max(parses_of_good)})")

    if any(category != "-" for _, category in by_category):
        for expected, title in (("+", "good"), ("*", "bad")):
            print(f"\n  {title} sentences by category (correct of total):")
            for (kind, category), (right, total) in sorted(by_category.items()):
                if kind == expected:
                    print(f"    {category:<18} {right:3d} of {total:3d}{'' if right == total else '   <--'}")

    if good_rejected:
        print("\nGood sentences that were rejected (with the most likely failed check):")
        for test_id, category, sentence in good_rejected:
            print(f"  {test_id:<6} [{category}] {sentence}")
            print(f"         {likely_reason(checker, sentence)}")
    if bad_accepted:
        print("\nBad sentences that were accepted:")
        for test_id, category, sentence, trees in bad_accepted:
            print(f"  {test_id:<6} [{category}] {sentence}")
            if args.trees:
                print(f"         {one_line(trees[0])}")
    sys.exit(0 if not good_rejected and not bad_accepted and not unknown else 1)


if __name__ == "__main__":
    main()
