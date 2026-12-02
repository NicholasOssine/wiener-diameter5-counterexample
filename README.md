# A 15-vertex counterexample to the diameter-5 Wiener index conjecture

**Nicholas — 1 December 2026**

The diameter-5 conjecture stated in the introduction of Cambie, Jooken and Nadjafi-Arani, *Maximum total distance under radius and diameter constraints* ([arXiv:2611.41641](https://arxiv.org/abs/2611.41641)), fails at n = 15: the theta graph θ(5,5,6) has larger Wiener index than every tree of order 15 and diameter 5.

## The conjecture

From the paper's introduction:

> "For d=5, we conjecture that an extremal graph can be chosen to be a tree for 6≤n≤20, except when n=11, and can be chosen to be a clique-rooted tree with a clique of order at least 3 for n>20."

Here W(G), the Wiener index (total distance), is the sum of d(u,v) over all unordered pairs of vertices. An *extremal graph* maximizes W among connected graphs of order n and diameter 5. The only stated exception is n = 11, so the claim covers n = 15.

## The counterexample: θ(5,5,6)

Join two vertices u and v by three internally disjoint paths with 5, 5 and 6 edges:

- Path A: u – a1 – a2 – a3 – a4 – v
- Path B: u – b1 – b2 – b3 – b4 – v
- Path C: u – c1 – c2 – c3 – c4 – c5 – v

This graph has 15 vertices, 16 edges and diameter exactly 5. For example, a2 and c3 are at distance 5. Its Wiener index is **W = 335**.

graph6 string (one labeling): `NhCGGC@?C?_A_G@???g`

## Why no tree reaches 335

There are 7741 trees on 15 vertices, and 519 of them have diameter exactly 5. The largest Wiener index among those 519 is **334**, attained by exactly one tree. That tree has a central edge ab: vertex a has two children with 2 leaves each, and b has two children with 3 and 2 leaves.

| Distance | Pairs in θ(5,5,6) | Pairs in best tree |
| --- | --- | --- |
| 1 | 16 | 14 |
| 2 | 19 | 21 |
| 3 | 22 | 22 |
| 4 | 25 | 28 |
| 5 | 23 | 20 |
| **W** | **335** | **334** |

Both columns cover all C(15,2) = 105 pairs. Every extremal graph of order 15 and diameter 5 therefore has W ≥ 335, so none of them is a tree.

## Verification

Run `python3 verify_theta_counterexample.py`. It needs networkx (`pip install networkx`) and finishes in under a second. The script:

1. builds θ(5,5,6) and computes its diameter and W with a plain breadth-first search;
2. enumerates all 7741 trees on 15 vertices and keeps those of diameter 5;
3. confirms that the best of them has W = 334.

The numbers were also cross-checked with nauty's `gentreeg` and with a separately written enumerator, which builds each diameter-5 tree from its central edge plus two rooted trees of height 2. As a consistency check, the same code reproduces the paper's n = 12 values: 198 for the best tree, and 197 for C11 with one vertex duplicated, which is θ(2,2,9).

## Remarks

- Only the finite-range d = 5 claim is affected. The paper's main Conjecture 1 (large n) and the n > 20 part are untouched.
- Among theta graphs, n = 15 is the only order from 6 to 20 where one beats every diameter-5 tree. I have not determined whether θ(5,5,6) is itself extremal at n = 15.
- The example was found by a computer-assisted search (exhaustive tree enumeration plus simulated annealing over diameter-5 graphs) carried out with an AI system. It was then verified independently and checked by hand.
