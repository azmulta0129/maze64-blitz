"""64-Maze Blitz solver.

Reads up to 64 mazes and prints, for each one, the length of the
shortest 4-direction path from S to E, or -1 when E is unreachable.

The judge feeds /input/<id>.in and reads /output/<id>.out, while the
public sample checker pipes stdin to stdout, so both interfaces are
supported: input files win when they exist, otherwise stdin is used.
"""

import glob
import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
TARGET = 69  # ord('E')


def shortest_path(rows, cols):
    """Breadth-first search over a wall-padded copy of the maze.

    Padding with a one-cell wall border means neighbour lookups never
    need bounds checks: stepping off the real maze always lands on a
    wall. Visited cells are overwritten with WALL, so the grid itself
    doubles as the visited set and no separate structure is needed.
    """
    width = cols + 2
    border = b"#" * width
    grid = bytearray(b"".join(
        [border] + [b"#" + row + b"#" for row in rows] + [border]
    ))
    start = grid.index(START)
    target = grid.index(TARGET)
    grid[start] = WALL

    # The neighbour checks are unrolled with local bindings: this loop
    # is the whole cost on large open mazes, and building a 4-tuple per
    # cell (the tidy version) measurably slows it down.
    frontier = [start]
    distance = 0
    wall = WALL
    while frontier:
        distance += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            neighbour = cell - 1
            if grid[neighbour] != wall:
                if neighbour == target:
                    return distance
                grid[neighbour] = wall
                append(neighbour)
            neighbour = cell + 1
            if grid[neighbour] != wall:
                if neighbour == target:
                    return distance
                grid[neighbour] = wall
                append(neighbour)
            neighbour = cell - width
            if grid[neighbour] != wall:
                if neighbour == target:
                    return distance
                grid[neighbour] = wall
                append(neighbour)
            neighbour = cell + width
            if grid[neighbour] != wall:
                if neighbour == target:
                    return distance
                grid[neighbour] = wall
                append(neighbour)
        frontier = nxt
    return -1


def solve(data):
    tokens = data.split()
    if not tokens:
        return b""
    cases = int(tokens[0])
    idx = 1
    answers = []
    for _ in range(cases):
        rows_count = int(tokens[idx])
        cols = int(tokens[idx + 1])
        idx += 2
        rows = tokens[idx:idx + rows_count]
        idx += rows_count
        answers.append(str(shortest_path(rows, cols)))
    return ("\n".join(answers) + "\n").encode()


def main():
    files = sorted(glob.glob("/input/*.in")) if os.path.isdir("/input") else []
    if files:
        os.makedirs("/output", exist_ok=True)
        results = []
        for path in files:
            with open(path, "rb") as fh:
                result = solve(fh.read())
            results.append(result)
            name = os.path.splitext(os.path.basename(path))[0] + ".out"
            with open(os.path.join("/output", name), "wb") as fh:
                fh.write(result)
        if len(results) == 1:
            sys.stdout.buffer.write(results[0])
        return
    sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
