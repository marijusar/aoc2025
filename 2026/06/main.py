from __future__ import annotations

from collections import defaultdict
import sys
from collections.abc import Hashable, Mapping
from numpy.typing import NDArray
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix


import networkx as nx


file = sys.argv[1]

known_coordinates = {
    "1" : (47.0,30.0),
    "2" : (29.0, 59.0),
    "3" : (56.0,35.0)
}

type Node = Hashable
type Point = tuple[float, float]
type Layout = dict[Node, NDArray[np.float64]]

def distance_layout(
    G: nx.Graph,
    known: Mapping[Node, Point],
    length_attr: str = "length",
    default_length: float = 1.0,
    min_gap: float = 2 ** 0.5,
) -> Layout:
    """Place loose nodes so every edge is as close as possible to its target length."""
    nodes = list(G)
    n = len(nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    is_known = np.array([v in known for v in nodes])
    known_pos = np.array([known[v] if v in known else (0.0, 0.0) for v in nodes], float)
    # Column index of each node's x in the variable vector (-1 for known nodes).
    var = np.full(n, -1)
    var[~is_known] = np.arange((~is_known).sum())
    nvar = 2 * int((~is_known).sum())

    # Pairs with a target length (edges) and pairs kept >= min_gap apart
    # (nodes two hops away; this is what stops the layout folding on itself).
    ea, eb, el = [], [], []
    for a, b, d in G.edges(data=True):
        ea.append(idx[a]); eb.append(idx[b]); el.append(d.get(length_attr, default_length))
    ga, gb = [], []
    for v in nodes:
        for w, dist in nx.single_source_shortest_path_length(G, v, cutoff=2).items():
            if dist == 2 and idx[v] < idx[w] and not (v in known and w in known):
                ga.append(idx[v]); gb.append(idx[w])
    A = np.array(ea + ga); B = np.array(eb + gb)
    L = np.array(el, float); m_e = len(L); m = len(A)

    def positions(x: NDArray[np.float64]) -> NDArray[np.float64]:
        P = known_pos.copy()
        P[~is_known] = x.reshape(-1, 2)
        return P

    def diffs(x):
        P = positions(x)
        D = P[A] - P[B]
        return D, np.maximum(np.linalg.norm(D, axis=1), 1e-12)

    def residuals(x):
        D, r = diffs(x)
        return np.concatenate([r[:m_e] - L, np.maximum(0.0, min_gap - r[m_e:])])

    # Analytic sparse Jacobian: d|pa-pb|/dpa = (pa-pb)/|pa-pb|.
    rows, cols, sel = [], [], []
    for k in range(m):
        for node, sign in ((A[k], 1.0), (B[k], -1.0)):
            if var[node] >= 0:
                for c in (0, 1):
                    rows.append(k); cols.append(2 * var[node] + c); sel.append((k, c, sign))
    rows = np.array(rows); cols = np.array(cols)
    sk = np.array([s[0] for s in sel]); sc = np.array([s[1] for s in sel]); ss = np.array([s[2] for s in sel])

    def jacobian(x):
        D, r = diffs(x)
        U = D / r[:, None]
        g = np.ones(m)
        g[m_e:] = np.where(r[m_e:] < min_gap, -1.0, 0.0)  # hinge is flat once satisfied
        vals = ss * U[sk, sc] * g[sk]
        return coo_matrix((vals, (rows, cols)), shape=(m, nvar)).tocsr()

    # Start from a spectral embedding (unfolded, roughly the right shape),
    # mapped onto the known points with a least-squares affine fit.
    spec = nx.spectral_layout(G)
    S = np.array([spec[v] for v in nodes])
    K = np.array([idx[v] for v in known])
    M, *_ = np.linalg.lstsq(np.c_[S[K], np.ones(len(K))], known_pos[K], rcond=None)
    x0 = (np.c_[S, np.ones(n)] @ M)[~is_known].ravel()

    x = least_squares(residuals, x0, jac=jacobian, method="trf").x
    P = positions(x)
    return {v: P[i] for i, v in enumerate(nodes)}

with open(file) as f:
    lines = [x.strip().split("-") for x in f.readlines()]

    adj_list: defaultdict[str, list[str]] = defaultdict(list)

    for line in lines:
        adj_list[line[0]] = line[1].split(",")

    graph: nx.Graph[str] = nx.Graph()

    for fr in adj_list.keys():
        graph.add_node(fr)

    for fr, to in adj_list.items():
        for n in to:
            graph.add_edge(fr, n)

    c: list[str] = nx.center(graph)  # pyright: ignore[reportUnknownMemberType]

    layout = distance_layout(graph, known_coordinates)

    print(layout['2026'])


