#!/usr/bin/env python3

import collections
import functools
import math
import sys
import operator

def main():
  lights = collections.defaultdict(set)
  with open(sys.argv[1]) as f:
    for line in [l.strip() for l in f.readlines()]:
      l, r = line.split('-')
      il = int(l)
      irs = {int(x) for x in r.split(',')}
      for i in irs:
        lights[il].add(i)
        lights[i].add(il)

  size = int(math.sqrt(len(lights)))
  corners = (k for k, v in lights.items() if len(v) == 2)

  print(functools.reduce(
    operator.and_,
    (walk(lights, c, size - 1) for c in corners)
  ))

def walk(lights, start, steps):
  seen = {start: 0}
  todo = [start]
  r = set()
  while todo:
    current = todo.pop(0)
    if seen[current] == steps:
      r.add(current)
      continue
    for neighbor in lights[current]:
      if neighbor not in seen:
        seen[neighbor] = seen[current] + 1
        todo.append(neighbor)

  return r

if __name__ == '__main__':
  main()