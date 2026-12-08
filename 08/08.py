#!/usr/bin/env python3

import math
import sys

def main():
  with open(sys.argv[1]) as f:
    lines = f.readlines()

  password = lines[0].split()[1]
  start = int(lines[1].split()[2])
  length = int(lines[2].split()[2])

  print(''.join(solve(password, start + i) for i in range(length)))
  print(''.join(solve(password, start + i + 100000000000000) for i in range(length)))

def solve(password, start):
  if start < len(password) + 1:
    return password[start-1]
  
  """
  The n-th iteration of the algorithm adds n characters to the string; therefore the total number of characters added after
  the n-th iteration is 1 + 2 + ... + (n-1) + n = n * (n + 1) / 2.

  Therefore to find which iteration added the N-th character, we need to solve n * (n + 1) / 2 = N, or rearranging into the
  standard quadratic form, n^2 + n - 2N = 0. Via the quadratic formula, and taking only the positive solution, we obtain
  n = (-1 + √(1 + 8N)) / 2. Rounding this value up gives the iteration that added the N-th character.

  The n-th iteration adds characters from (N - n + 1) to N to the string; we take the offset into this range and then invert
  it due to the inversion in the algorithm.

  Then just a matter of recursing down the string until we reach a character in the original password; that happens in O(√N)
  steps so is relatively quick.
  """

  characters_after_seed = start - len(password)
  iteration = math.ceil((-1 + math.sqrt(8*characters_after_seed + 1)) / 2)
  iteration_end = iteration * (iteration + 1) // 2
  iteration_start = iteration_end - iteration + 1
  offset_within_iteration = characters_after_seed - iteration_start
  reverse_offset = iteration - offset_within_iteration - 1
  source = iteration + reverse_offset

  return solve(password, source)

if __name__ == '__main__':
  main()