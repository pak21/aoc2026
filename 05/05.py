#!/usr/bin/env python3

import itertools
import sys

def main():
  with open(sys.argv[1]) as f:
    buttons = [s[1:-1] for s in f.read().strip().split()]

  part1(buttons)
  part2(buttons)

def part1(buttons):
  combos = (itertools.product(buttons, repeat=l) for l in range(4))
  print(sum({run_combo(c) for c in itertools.chain.from_iterable(combos)}))

def run_combo(combo):
  n = 0
  for b in combo:
    n = step(n, b)
  return n

def part2(buttons):
  seen = {0}
  todo = [0]

  while todo:
    current = todo.pop(0)
    for b in buttons:
      next_value = step(current, b)
      if next_value not in seen:
        seen.add(next_value)
        todo.append(next_value)

  print(sum(seen))

def step(n, b):
  match len(b):
    case 1: m = 10 * n + int(b)

    case 2:
      match b[0]:
        case '*': m = n * int(b[1])
        case '/': m = n // int(b[1])

    case 3: m = int(f'{n:o}')
    
    case 4:
      match b[1:3]:
        case '->': m = int(str(n).replace(b[0], b[3]))
        case 'ks': m = n // 10

  return m if m < 10000 else n

if __name__ == '__main__':
  main()