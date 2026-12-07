#!/usr/bin/env python3

import sys

MODULOS = {c: i for i, c in enumerate('oygbvr', start=1)}

def main():
  with open(sys.argv[1]) as f:
    programs = [[MODULOS[c] for c in l.strip()] for l in f.readlines()]

  for p in programs:
    part1 = run(p)
    part2 = run(sorted(p, reverse=True))
    print(part1, part2)

def run(program):
  pos = 0
  for s in program:
    s2 = (s - pos) % 6
    pos += s2 if s2 != 0 else 6
  return pos

if __name__ == '__main__':
  main()