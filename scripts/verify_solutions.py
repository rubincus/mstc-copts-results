"""Verify the published MSTC solutions against the original instance files (Python standard library only).

For every row of data/new_best_known.csv the script finds the instance file under --instances (searched
recursively by file name), checks its SHA-256 against data/instances_manifest.csv, and checks that the solution in
solutions/<family>/<instance>.txt
  - lists n - 1 distinct edges of the instance, each with the weight the instance gives it;
  - forms a spanning tree (no cycle, so with n - 1 edges it is connected);
  - contains no conflicting pair (the conflict section of the instance is read line by line, so the largest
    files, with millions of pairs, need little memory);
  - has the total weight given in the table.
Instance formats: GCCLib (comment lines starting with '#', a name line, then n, m, p, m lines 'u v w' and p lines
'u1 v1 u2 v2' giving the two conflicting edges by their endpoints) and the format of the CCPR, RTS and ERS files (the
same without comments and name line; RTS and ERS list every conflicting pair in both orders).

usage: python scripts/verify_solutions.py --instances DIR [--only NAME,...]
"""
import argparse
import csv
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def data_lines(fh):
    for line in fh:
        s = line.strip()
        if s and not s.startswith("#"):
            yield s


def check(instance, solution, claimed):
    """Return (ok, message)."""
    sol = []
    with open(solution) as fh:
        for s in data_lines(fh):
            u, v, w = map(int, s.split()[:3])
            sol.append((u, v, w))
    with open(instance) as fh:
        it = data_lines(fh)
        first = next(it)
        tok = first.split()
        if not (len(tok) == 1 and tok[0].isdigit()):     # GCCLib: name line
            first = next(it)
        n = int(first.split()[0]); m = int(next(it).split()[0]); next(it)     # p is recounted
        edge = {}
        for i in range(m):
            u, v, w = map(int, next(it).split()[:3])
            edge[(min(u, v), max(u, v))] = (i, w)
        if len(sol) != n - 1:
            return False, f"{len(sol)} edges, a spanning tree of {n} vertices has {n - 1}"
        chosen, total = set(), 0
        parent = {}
        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]; x = parent[x]
            return x
        for u, v, w in sol:
            key = (min(u, v), max(u, v))
            if key not in edge: return False, f"edge {u} {v} is not in the instance"
            i, wi = edge[key]
            if wi != w: return False, f"edge {u} {v} weighs {wi} in the instance, {w} in the solution"
            if i in chosen: return False, f"edge {u} {v} listed twice"
            a, b = find(u), find(v)
            if a == b: return False, f"edge {u} {v} closes a cycle"
            parent[a] = b; chosen.add(i); total += w
        vertices = {x for u, v, _ in sol for x in (u, v)}
        if len(vertices) != n: return False, f"the tree touches {len(vertices)} of {n} vertices"
        for s in it:
            t = s.split()
            if len(t) < 4: continue
            a, b, c, d = map(int, t[:4])
            e, f = edge.get((min(a, b), max(a, b))), edge.get((min(c, d), max(c, d)))
            if e and f and e[0] != f[0] and e[0] in chosen and f[0] in chosen:
                return False, f"conflicting pair in the tree: ({a} {b}) and ({c} {d})"
    if total != claimed: return False, f"weight {total}, the table says {claimed}"
    return True, f"weight {total}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--instances", required=True, help="folder with the original instance files (searched recursively)")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    files = {}     # several files can share a name (the RTS files reappear in ERS, with the conflicts listed differently)
    for dirpath, _, names in os.walk(a.instances):
        for nm in names: files.setdefault(nm, []).append(Path(dirpath) / nm)
    manifest = {(r["family"], r["file"]): r["sha256"] for r in csv.DictReader(open(ROOT / "data" / "instances_manifest.csv"))}
    rows = list(csv.DictReader(open(ROOT / "data" / "new_best_known.csv")))
    if a.only: rows = [r for r in rows if r["instance"] in a.only.split(",")]
    ok = bad = missing = 0
    for r in rows:
        fam, fn = r["family"], r["instance"]
        cands = files.get(fn, [])
        if not cands:
            print(f"MISSING  {fam:5s} {fn}"); missing += 1; continue
        inst = next((p for p in cands if sha256(p) == manifest.get((fam, fn))), None)
        if inst is None:
            print(f"FAIL     {fam:5s} {fn}: no file with this name matches the published SHA-256"); bad += 1; continue
        good, msg = check(inst, ROOT / "solutions" / fam / (Path(fn).stem + ".txt"), int(r["value"]))
        print(f"{'OK  ' if good else 'FAIL'}     {fam:5s} {fn}: {msg}")
        ok += good; bad += not good
    print(f"\n{ok} verified, {bad} failed, {missing} instance files not found")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
