"""Prepare all seven-vertex, sixteen-edge simple graphs up to isomorphism.

Uses NetworkX's complete atlas through seven vertices. The previously counted
K7-minus-C5 case is recorded but not sent to the new engine.
"""

import argparse
import json
from pathlib import Path

import networkx as nx

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", required=True, type=Path)
parser.add_argument("--engine-input", required=True, type=Path)
args = parser.parse_args()

records = []
lines = []
for index, complement in enumerate(nx.graph_atlas_g()):
    if len(complement) != 7 or complement.number_of_edges() != 5:
        continue
    graph = nx.complement(complement)
    degree_pattern = sorted(dict(complement.degree()).values())
    previous = degree_pattern == [0, 0, 2, 2, 2, 2, 2]
    edges = sorted(tuple(sorted(edge)) for edge in graph.edges())
    records.append({
        "atlas_index": index,
        "missing_edges": sorted(tuple(sorted(edge)) for edge in complement.edges()),
        "edges": edges,
        "degree_pattern": sorted(dict(graph.degree()).values()),
        "reuse_previous_cycle_record": previous,
    })
    if not previous:
        lines.append(f"{index} 7 16")
        lines.extend(f"{a} {b}" for a, b in edges)
if len(records) != 21 or sum(row["reuse_previous_cycle_record"] for row in records) != 1:
    raise RuntimeError("Unexpected atlas slice.")
args.output.write_text(json.dumps({
    "networkx_version": nx.__version__,
    "atlas_url": "https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html",
    "graphs": records,
}, indent=2) + "\n")
args.engine_input.write_text("\n".join(lines) + "\n")
