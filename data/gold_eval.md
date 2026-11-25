# Reference trees for the evaluation: ten new sentences

A second set of reference (gold) trees, next to the ten of the assignment's own sentences in `sentences.md`.

- The sentences are every tenth good sentence of `eval200.txt` (P005, P015, ..., P095), so they were not picked by hand.
- The trees were drawn by hand, following the conventions of `sentences.md` section 1, **before** the parser was run on these sentences.
- Where a sentence has more than one possible structure, the tree shows the reading a person would understand (noted under the tree).

### P005 – The man gave the woman a present.

```tree P005
[S
  [NP [DT The] [Nom [NN man]]]
  [VP
    [VBD gave]
    [NP [DT the] [Nom [NN woman]]]
    [NP [DT a] [Nom [NN present]]]]]
```

### P015 – The company found a new place for the meeting.

```tree P015
[S
  [NP [DT The] [Nom [NN company]]]
  [VP
    [VBD found]
    [NP
      [DT a]
      [Nom
        [ADJP [JJ new]]
        [Nom [Nom [NN place]] [PP [IN for] [NP [DT the] [Nom [NN meeting]]]]]]]]]
```

`for the meeting` describes the place, so it is attached to the noun, not to the verb.

### P025 – The house is very old.

```tree P025
[S
  [NP [DT The] [Nom [NN house]]]
  [VP [VBZ is] [ADJP [RB very] [JJ old]]]]
```

### P035 – I feel bad today.

```tree P035
[S
  [NP [PRP I]]
  [VP [VP [VBP feel] [ADJP [JJ bad]]] [NP [Nom [NN today]]]]]
```

### P045 – We will be working tomorrow.

```tree P045
[S
  [NP [PRP We]]
  [VP
    [MD will]
    [VP [VB be] [VP [VP [VBG working]] [NP [Nom [NN tomorrow]]]]]]]
```

The time expression is attached to the main verb's phrase, as in the Penn Treebank example of Slide09 p. 65.

### P055 – You must not use this room.

```tree P055
[S
  [NP [PRP You]]
  [VP [MD must] [RB not] [VP [VB use] [NP [DT this] [Nom [NN room]]]]]]
```

### P065 – Was the meeting long?

```tree P065
[S [VBD Was] [NP [DT the] [Nom [NN meeting]]] [ADJP [JJ long]]]
```

### P075 – Who gave you this book?

```tree P075
[S
  [WHNP [WP Who]]
  [VP [VBD gave] [NP [PRP you]] [NP [DT this] [Nom [NN book]]]]]
```

### P085 – Help your friends.

```tree P085
[S [VP [VB Help] [NP [PRP$ your] [Nom [NNS friends]]]]]
```

### P095 – Both children like fruit.

```tree P095
[S
  [NP [DT Both] [Nom [NNS children]]]
  [VP [VBP like] [NP [Nom [NN fruit]]]]]
```
