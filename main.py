import sys
import os
import glob


def solve(data):
    tokens = data.split()
    if not tokens:
        return b""
    t = int(tokens[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(tokens[idx])
        c = int(tokens[idx + 1])
        idx += 2
        rows = tokens[idx:idx + r]
        idx += r
        w = c + 2
        wall = b"#" * w
        grid = bytearray(b"".join([wall] + [b"#" + row + b"#" for row in rows] + [wall]))
        start = grid.index(83)  # 'S'
        target = grid.index(69)  # 'E'
        grid[start] = 35  # mark visited as wall
        frontier = [start]
        dist = 0
        answer = -1
        while frontier and answer < 0:
            dist += 1
            nxt = []
            append = nxt.append
            for x in frontier:
                y = x - 1
                if grid[y] != 35:
                    if y == target:
                        answer = dist
                        break
                    grid[y] = 35
                    append(y)
                y = x + 1
                if grid[y] != 35:
                    if y == target:
                        answer = dist
                        break
                    grid[y] = 35
                    append(y)
                y = x - w
                if grid[y] != 35:
                    if y == target:
                        answer = dist
                        break
                    grid[y] = 35
                    append(y)
                y = x + w
                if grid[y] != 35:
                    if y == target:
                        answer = dist
                        break
                    grid[y] = 35
                    append(y)
            frontier = nxt
        out.append(str(answer))
    return ("\n".join(out) + "\n").encode()


def main():
    # Brief mentions /input/<id>.in -> /output/<id>.out, while the public
    # sample checker pipes stdin -> stdout. Support both: if input files
    # exist, write output files (and echo a single file's result to stdout);
    # otherwise read stdin and write stdout.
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
