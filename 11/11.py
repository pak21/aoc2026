#!/usr/bin/env python3

import sys

def main():
  with open(sys.argv[1]) as f:
    program = [parse(l.strip()) for l in f.readlines()]

  print(run(program, 2026))
  print(reverse_run(program, 2026))

def parse(line):
  words = line.split()
  return (
    ('+', int(words[4])) if words[3] == '+' else ('-', int(words[2])),
    (words[7], int(words[8])) if len(words) == 9 else None
  )

def run(program, acc):
  for op, cond in program:
    if (
      cond is None or
      (cond[0] == '<' and acc < cond[1]) or
      (cond[0] == '>' and acc > cond[1])
    ):
      match op:
        case ('+', n): acc += n
        case ('-', n): acc = n - acc

  return acc

def reverse_run(program, target):
  target_ranges = [(target, target+1)]
  for op, cond in program[::-1]:
    new_ranges = []
    for old_range in target_ranges:
      match op:
        case ('+', n): new_range = (old_range[0] - n, old_range[1] - n)
        case ('-', n): new_range = (n - old_range[1] + 1, n - old_range[0] + 1)

      match cond:
        case None:
          new_ranges.append(new_range)
        case ('<', n):
          if new_range[0] <= n:
            new_ranges.append((new_range[0], min(n, new_range[1])))
          if old_range[1] >= n:
            new_ranges.append((max(old_range[0], n), old_range[1]))
        case ('>', n):
          if new_range[1] >= n:
            new_ranges.append((max(new_range[0], n+1), new_range[1]))
          if old_range[0] <= n:
            new_ranges.append((old_range[0], min(n+1, old_range[1])))

    target_ranges = combine_ranges(sorted(new_ranges))

  return sum(end - start for start, end in target_ranges)

def combine_ranges(ranges):
  combined = []
  current_start, current_end = ranges[0]
  for start, end in ranges[1:]:
    if start <= current_end:
      current_end = end
    else:
      combined.append((current_start, current_end))
      current_start = start
      current_end = end
  combined.append((current_start, current_end))
  return combined

if __name__ == '__main__':
  main()