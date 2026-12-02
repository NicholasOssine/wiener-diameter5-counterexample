"""
Counterexample to the diameter-5 conjecture in
  S. Cambie, J. Jooken, M. Nadjafi-Arani,
  "Maximum total distance under radius and diameter constraints", arXiv:2611.41641 (Dec 2026):

  "For d=5, we conjecture that an extremal graph can be chosen to be a tree for 6 <= n <= 20,
   except when n=11, and can be chosen to be a clique-rooted tree with a clique of order at
   least 3 for n>20."

Extremal = maximum Wiener index W(G) (sum of distances over unordered vertex pairs) among
connected graphs of order n and diameter 5.

At n = 15, the theta graph theta(5,5,6) (two vertices joined by three internally disjoint
paths of lengths 5, 5, 6) has diameter 5 and W = 335, while every diameter-5 tree on
15 vertices has W <= 334. Hence no extremal graph of order 15 is a tree.

Run:  python3 verify_theta_counterexample.py      (needs networkx only for the tree enumeration)
"""
from collections import deque, Counter


def theta(a, b, c):
    """adjacency dict of theta(a,b,c): endpoints 'u','v' joined by paths with a, b, c edges"""
    adj = {}
    def edge(x, y):
        adj.setdefault(x, set()).add(y); adj.setdefault(y, set()).add(x)
    for L, tag in ((a, "A"), (b, "B"), (c, "C")):
        path = ["u"] + [f"{tag}{i}" for i in range(1, L)] + ["v"]
        for x, y in zip(path, path[1:]):
            edge(x, y)
    return adj


def bfs(adj, s):
    d = {s: 0}; q = deque([s])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in d:
                d[y] = d[x] + 1; q.append(y)
    return d


def stats(adj):
    V = list(adj); D = {v: bfs(adj, v) for v in V}
    assert all(len(D[v]) == len(V) for v in V), "disconnected"
    pairs = [D[a][b] for i, a in enumerate(V) for b in V[i + 1:]]
    return len(V), sum(len(s) for s in adj.values()) // 2, max(pairs), sum(pairs), Counter(pairs)


n, m, diam, W, hist = stats(theta(5, 5, 6))
print(f"theta(5,5,6): n={n}, m={m}, diameter={diam}, W={W}, distance histogram={dict(sorted(hist.items()))}")
assert (n, diam, W) == (15, 5, 335)

import networkx as nx
total = 0; d5 = 0; best = 0
for T in nx.nonisomorphic_trees(15):
    total += 1
    adj = {v: set(T[v]) for v in T}
    _, _, dT, WT, _ = stats(adj)
    if dT == 5:
        d5 += 1; best = max(best, WT)
print(f"trees on 15 vertices: {total} (expected 7741); with diameter 5: {d5}; max W among them: {best}")
assert total == 7741 and best == 334
print("=> theta(5,5,6) beats every diameter-5 tree on 15 vertices (335 > 334): the conjecture fails at n = 15.")
