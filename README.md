# 64-Maze Blitz — fastest Python solver

![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)
![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/azmulta0129/maze64-blitz/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/azmulta0129/maze64-blitz/reward.svg)

An original entry in make.fun's
["64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
bounty on [make.fun](https://make.fun).

`main.py` (Python 3, standard library only) reads a batch of mazes and
answers, for each one, the fewest 4-direction steps from `S` to `E`, or
`-1` when `E` cannot be reached. Input: `T`, then per maze `R C` and `R`
rows of `.` / `#` / `S` / `E`. Output: one answer per line, in order.

In grading it reads the only file in `/input/` (`/input/<id>.in`) and
writes `/output/<id>.out`; with no `/input` files it reads stdin and
writes stdout, so the public sample check works too:

```sh
python3 main.py < sample.txt
```

## How it is fast

- The whole input is split once as bytes; no per-cell Python objects.
- Each maze is laid out flat with a one-cell wall border, so neighbour
  checks are plain index arithmetic (`x-1`, `x+1`, `x-w`, `x+w`) with no
  bounds tests and no row wrap-around.
- Breadth-first search expands layer by layer, marking visited cells by
  overwriting them with `#` in a `bytearray` — no visited set, no queue
  of coordinate pairs, no distance array. The first time the frontier
  touches `E`, the layer number is the answer.

## License

MIT — see [LICENSE](LICENSE).
