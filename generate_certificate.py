"""Enumerate directed column cycles and solve the resulting diagram problems."""

import argparse
from collections import Counter, deque
from itertools import permutations
import json
from pathlib import Path
import runpy
from types import SimpleNamespace

import numpy as np


if not __debug__:
    raise SystemExit("Run without -O or -OO")

ROOT = Path(__file__).resolve().parent
SIZE = 8


def passages():
    assignments = np.array(list(permutations(range(SIZE - 2))))
    for column in range(1, SIZE - 2):
        for left in range(column):
            for right in range(column + 2, SIZE):
                singles = [(value,) for value in range(SIZE)
                           if value not in (left, column, column + 1, right)]
                for upper in [(column, right), (right, column)]:
                    cycles = np.array([(left, column + 1) + sum(order, ())
                                       for order in permutations([upper] + singles)], dtype=np.int16)
                    free = cycles[(cycles != left) & (cycles != upper[0])].reshape(-1, SIZE - 2)
                    destinations = np.empty_like(cycles)
                    destinations[np.arange(len(cycles))[:, None], cycles] = np.roll(cycles, -1, axis=1)
                    sources = free[:, assignments].reshape(-1, SIZE - 2)
                    targets = destinations[np.arange(len(cycles))[:, None, None],
                                           free[:, assignments]].reshape(-1, SIZE - 2)
                    low = np.argmax((sources == column) | (targets == column), axis=1)
                    high = np.argmax(sources == column + 1, axis=1)
                    for row in range(1, SIZE - 2):
                        valid = (low < row) & (high >= row)
                        starts = np.insert(sources[valid], [row, row], [left, upper[0]], axis=1)
                        ends = np.insert(targets[valid], [row, row], [column + 1, upper[1]], axis=1)
                        yield row, starts, ends


def trace(starts, ends):
    batch = np.arange(len(starts))
    rows = np.arange(SIZE)
    from_row = ends.argsort(axis=1)
    to_row = starts.argsort(axis=1)
    visit = np.empty_like(starts)
    current = np.zeros(len(starts), dtype=int)
    for rank in rows:
        visit[batch, current] = rank
        current = to_row[batch, ends[batch, current]]
    inside_row = (starts[:, :, None] - rows) * (ends[:, :, None] - rows) < 0
    inside_column = (from_row[:, None, :] - rows[:, None]) * (to_row[:, None, :] - rows[:, None]) < 0
    grid, row, col = np.nonzero(inside_row & inside_column)
    right = ends[grid, row] > starts[grid, row]
    up = to_row[grid, col] > from_row[grid, col]
    code = 4 * (row * SIZE + col) + (right != up)
    horizontal = 2 * SIZE * visit[grid, row] + np.where(right, col, SIZE - 1 - col)
    vertical = 2 * SIZE * visit[grid, from_row[grid, col]] + SIZE + np.where(up, row, SIZE - 1 - row)
    order = np.lexsort((np.r_[horizontal, vertical], np.r_[grid, grid]))
    flat = np.r_[code, code + 2][order].tolist()
    offset = 0
    for count in np.bincount(grid, minlength=len(starts)).tolist():
        yield flat[offset:offset + 2 * count]
        offset += 2 * count


def census(rules):
    counts = Counter()
    for row, starts, ends in passages():
        original = [rules.classify(rules.relabel(word)) for word in trace(starts, ends)]
        for marks in (starts, ends):
            marks[:, [row, row + 1]] = marks[:, [row + 1, row]]
        final = (rules.classify(rules.relabel(word)) for word in trace(starts, ends))
        counts.update(zip(original, final, strict=True))
    return counts


def shortest_chain(rules, start):
    queue = deque([(start, [])])
    seen = {start}
    while queue:
        word, moves = queue.popleft()
        for step in sorted(rules.triangle_moves(word)):
            kind, reduced = rules.classify(step)
            if not reduced:
                if kind not in (rules.UNKNOT, rules.TREFOIL):
                    raise ValueError("unexpected exclusion")
                return moves + [step]
            if reduced not in seen:
                queue.append((reduced, moves + [step]))
                seen.add(reduced)
    raise ValueError(f"no terminating path for {start}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checker", type=Path, help="PC-000795 official check.py")
    args = parser.parse_args()
    rules = SimpleNamespace(**runpy.run_path(str(args.checker)))
    counts = census(rules)
    assert counts.total() == (96 + 120) * 24 * 35**2
    masks = Counter()
    relevant = set()
    unresolved = set()
    for ((first, before), (second, after)), amount in counts.items():
        masks[first, second] += amount
        pending = {before, after} - {()}
        unresolved.update(pending)
        if ((first & rules.TREFOIL and second & rules.UNKNOT) or
                (first & rules.UNKNOT and second & rules.TREFOIL)):
            relevant.update(pending)
    print("Normalized sites:", counts.total(), "masks:", sorted(masks.items()))
    print("Unresolved:", len(unresolved), "flux-relevant:", len(relevant), flush=True)
    proofs = [{"word": word, "moves": shortest_chain(rules, word)} for word in sorted(unresolved)]
    data = json.dumps({"grid_number": SIZE, "proofs": proofs}, separators=(",", ":")) + "\n"
    if len(data) > rules.MAX_BYTES:
        raise ValueError("certificate exceeds byte limit")
    solved = rules.check_proofs(json.loads(data)["proofs"])
    print("Chain lengths:", sorted(Counter(len(entry["moves"]) for entry in proofs).items()))
    print("Types:", Counter(solved.values()), "moves:", sum(len(entry["moves"]) for entry in proofs))
    flux = Counter()
    for ((first, before), (second, after)), amount in counts.items():
        flux[solved.get(before, first), solved.get(after, second)] += 4 * amount
    assert all(kind in (rules.UNKNOT, rules.TREFOIL, rules.OTHER) for pair in flux for kind in pair)
    assert flux[rules.TREFOIL, rules.UNKNOT] > flux[rules.UNKNOT, rules.TREFOIL]
    print("Final counts (all orientations):", sorted(flux.items()))
    output = ROOT / "submission" / "certificate.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(data, encoding="utf-8")


if __name__ == "__main__":
    main()
