#!/usr/bin/env python3

import itertools
import sys

def main():
  with open(sys.argv[1]) as f:
    puzzles = [
      {(x, y) for (y, l) in enumerate(s.split('\n')) for (x, c) in enumerate(l) if c == '#'}
      for s
      in f.read().strip().split('\n\n')
    ]

  for p in puzzles:
    solve(p)

def solve(p):
  squares = set()
  onaxis = set()
  for l1, l2 in itertools.combinations(p, 2):
    v12 = (l2[0] - l1[0], l2[1] - l1[1])

    v23 = (-v12[1], v12[0])
    l3 = (l2[0] + v23[0], l2[1] + v23[1])

    v34 = (-v12[0], -v12[1])
    l4 = (l3[0] + v34[0], l3[1] + v34[1])

    if l3 in p and l4 in p:
      square = frozenset({l1, l2, l3, l4})
      squares.add(square)
      if v12[0] == 0 or v12[1] == 0:
        onaxis.add(square)

  print(len(onaxis), len(squares))

if __name__ == '__main__':
  main()