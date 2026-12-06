from __future__ import annotations

from collections import defaultdict
import sys
import networkx as nx


file = sys.argv[1]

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
    print(c)
