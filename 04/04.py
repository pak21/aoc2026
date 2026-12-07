#!/usr/bin/env python3

import sys

def main():
  with open(sys.argv[1]) as f:
    strings = [l.strip() for l in f]

  print(sum(reprint(preprocess(s)) for s in strings))
  print(reprint(preprocess(''.join(strings))))

def preprocess(s):
  return {i: c for i, c in enumerate(s) if c != '?'}

def reprint(barcode):
  for l in range(1, 2 + (max(barcode.keys()) if barcode else 0)):
    if reprint_length(barcode, l):
      return l

def reprint_length(barcode, l):
  constraints = {}

  for i, c in barcode.items():
    pos = i % l
    match constraints.get(pos):
      case None:
        constraints[pos] = c
      case c2 if c2 != c:
        return False

  return True

if __name__ == '__main__':
  main()