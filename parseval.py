#!/usr/bin/env python3
"""Evaluate the parser's trees against reference trees with the PARSEVAL measures.

    python3 parseval.py                        the ten sentences of the assignment (data/sentences.md)
    python3 parseval.py data/gold_eval.md      any file with reference trees in ```tree ID ... ``` blocks

The measures (Black et al., 1991; SLP2 §14.7)
---------------------------------------------
A constituent is a phrase of a tree: its label and the words it covers, for
example "NP over words 2 to 4". Tags (the level directly above a word) are
not counted as constituents; they are scored separately as tag accuracy.

A constituent of the parser's tree is correct if the reference tree has a
constituent with the same label, the same first word and the same last word.

    labeled precision = correct constituents / constituents in the parser's tree
    labeled recall    = correct constituents / constituents in the reference tree
    F1                = 2 * precision * recall / (precision + recall)
    cross-brackets    = constituents of the parser's tree that overlap a
                        constituent of the reference tree without one being
                        inside the other:  reference ((A B) C), parser (A (B C))
    exact match       = the parser's tree is identical to the reference tree

Totals are computed over all constituents of the test set together (as the
standard program evalb does), not as the average of the per-sentence values.

One tree against one tree
-------------------------
The measures compare a single tree with the reference, but our parser returns
every tree the grammar allows and has no way to rank them. Two scores are
therefore reported:

    first tree   the first tree the parser returns (what a user would see first)
    best tree    the tree closest to the reference (the best the grammar can do;
                 an upper bound, since it uses the reference to choose)

A sentence the parser rejects has no tree: it contributes nothing correct.
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from check_grammar import Checker, leaves, read_tree
from paths import CNF_FILE, GOLD_FILE, GRAMMAR_FILE


def constituents(tree):
    """Return (Counter of (label, start, end) for every phrase, list of tags).

    Works for reference trees (label, children) and for parser trees
    (label, children, features). Positions count words from 0.
    """
    phrases = Counter()
    tags = []

    def walk(node, start):
        label, children = node[0], node[1]
        if isinstance(children[0], str):          # a tag over a word
            tags.append(label)
            return start + 1
        end = start
        for child in children:
            end = walk(child, end)
        phrases[(label, start, end)] += 1
        return end

    walk(tree, 0)
    return phrases, tags


def crossing(hypothesis, reference):
    """Number of hypothesis constituents that cross a reference constituent."""
    count = 0
    for (_, start, end), n in hypothesis.items():
        for (_, ref_start, ref_end) in reference:
            if start < ref_start < end < ref_end or ref_start < start < ref_end < end:
                count += n
                break
    return count


def f1(precision, recall):
    return 2 * precision * recall / (precision + recall) if precision + recall else 0.0


def score(tree, gold_phrases, gold_tags):
    """Compare one parser tree with the reference. Return a dict of counts."""
    phrases, tags = constituents(tree)
    correct = sum((phrases & gold_phrases).values())
    return {
        "correct": correct,
        "hypothesis": sum(phrases.values()),
        "reference": sum(gold_phrases.values()),
        "crossing": crossing(phrases, gold_phrases),
        "tags_correct": sum(a == b for a, b in zip(tags, gold_tags)),
        "tags": len(gold_tags),
        "exact": phrases == gold_phrases and tags == gold_tags,
    }


def no_tree(gold_phrases, gold_tags):
    """The counts for a sentence the parser rejected."""
    return {"correct": 0, "hypothesis": 0, "reference": sum(gold_phrases.values()), "crossing": 0,
            "tags_correct": 0, "tags": len(gold_tags), "exact": False}


def measures(counts):
    precision = counts["correct"] / counts["hypothesis"] if counts["hypothesis"] else 0.0
    recall = counts["correct"] / counts["reference"] if counts["reference"] else 0.0
    return precision, recall, f1(precision, recall)


def main():
    parser = argparse.ArgumentParser(description="PARSEVAL evaluation against reference trees.")
    parser.add_argument("file", nargs="?", type=Path, default=GOLD_FILE)
    args = parser.parse_args()

    checker = Checker(GRAMMAR_FILE, CNF_FILE)
    text = args.file.read_text(encoding="utf-8")
    gold_trees = [(tree_id, read_tree(tree_text))
                  for tree_id, tree_text in re.findall(r"```tree (\S+)\n(.*?)```", text, re.S)]
    if not gold_trees:
        sys.exit(f"no reference trees found in {args.file}")

    print(f"{args.file.name}: {len(gold_trees)} sentences with reference trees\n")
    print("                      first tree                      best tree")
    print("  id    trees  ref   prec   rec    F1   cross exact    F1   exact   sentence")
    totals = {"first": Counter(), "best": Counter()}
    parsed = 0
    for tree_id, gold in gold_trees:
        sentence = " ".join(leaves(gold))
        gold_phrases, gold_tags = constituents(gold)
        trees = checker.parses(sentence)
        if trees:
            parsed += 1
            scores = [score(tree, gold_phrases, gold_tags) for tree in trees]
            first = scores[0]
            best = max(scores, key=lambda s: (measures(s)[2], s["exact"]))
        else:
            first = best = no_tree(gold_phrases, gold_tags)
        totals["first"].update(first)
        totals["best"].update(best)
        p, r, f = measures(first)
        print(f"  {tree_id:<6}{len(trees):4d} {first['reference']:4d}  {100 * p:5.1f} {100 * r:5.1f} {100 * f:5.1f}"
              f"  {first['crossing']:4d}  {'yes' if first['exact'] else 'no ':<3}  {100 * measures(best)[2]:5.1f}"
              f"   {'yes' if best['exact'] else 'no ':<3}   {sentence}")

    n = len(gold_trees)
    print(f"\n  sentences with at least one tree: {parsed} of {n}")
    for name, title in (("first", "first tree"), ("best", "best tree")):
        total = totals[name]
        p, r, f = measures(total)
        print(f"\n  {title}")
        print(f"    labeled precision   {100 * p:5.1f}%   ({total['correct']} of {total['hypothesis']} constituents of the parser's trees)")
        print(f"    labeled recall      {100 * r:5.1f}%   ({total['correct']} of {total['reference']} constituents of the reference trees)")
        print(f"    F1                  {100 * f:5.1f}%")
        print(f"    cross-brackets      {total['crossing']} in total, {total['crossing'] / n:.2f} per sentence")
        print(f"    exact match         {total['exact']} of {n} sentences  ({100 * total['exact'] / n:.0f}%)")
        print(f"    tag accuracy        {100 * total['tags_correct'] / total['tags']:5.1f}%   ({total['tags_correct']} of {total['tags']} words)")


if __name__ == "__main__":
    main()
