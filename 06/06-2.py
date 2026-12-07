#!/usr/bin/env python3

import collections
import dataclasses
import math
import sys

@dataclasses.dataclass
class Transform:
  invert: bool
  flip_x: bool
  flip_y: bool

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

  match size:
    case 3:
      target_light = 7
      goal1 = (11, 20)
      g12 = (1, -2)
      g23 = (-2, 2)
      g31 = (1, 0)
    case 41:
      target_light = 2026
      goal1 = (47, 30)
      g12 = (18, -29)
      g23 = (-27, 24)
      g31 = (9, 5)

  bottom_left, bottom_right = find_adjacent_corners(lights, size)

  locs = {l: find_location(lights, l, bottom_left, bottom_right, size) for l in [1, 2, 3, target_light]}

  transformation = find_transform(
    diff(locs[1], locs[2]), diff(locs[2], locs[3]), diff(locs[3], locs[1]),
    g12, g23, g31
  )

  target = apply_transform(locs[target_light], transformation, size)
  offset = diff(goal1, apply_transform(locs[1], transformation, size))
  print((target[0] + offset[0], target[1] + offset[1]))

# Find an arbitrary pair of adjacent corners
def find_adjacent_corners(lights, size):
  corners = [k for k, v in lights.items() if len(v) == 2]
  bottom_left = corners[0]

  # corners[1] must either be adjacent to corners[0] or opposite to it
  # If corners[1] is opposite to corners[0], then corners[2] must be adjacent
  d01 = path(corners[0], corners[1], lights)
  bottom_right = corners[1] if d01 == size - 1 else corners[2]

  return bottom_left, bottom_right

def find_location(lights, l, bottom_left, bottom_right, size):
  bottom_left_dist = path(bottom_left, l, lights)
  bottom_right_dist = path(bottom_right, l, lights)

  # For any point (x, y), the distances are (x + y) and ((size - 1 - x) + y) from bottom_left (0, 0)
  # and bottom_right (size - 1, 0) respectively; therefore the sum of the distances is (size - 1) + 2y
  # and we can trivially get the coordinates
  y = ((bottom_left_dist + bottom_right_dist) - (size - 1)) // 2
  return (bottom_left_dist - y, y)

# Find the shortest path from start to end
def path(start, end, lights):
  seen = {start: 0}
  todo = [start]
  while todo:
    current = todo.pop(0)
    if current == end:
      return seen[current]
    for neighbor in lights[current]:
      if neighbor not in seen:
        seen[neighbor] = seen[current] + 1
        todo.append(neighbor)

  raise Exception(f"No path found from {start} to {end}")

def diff(a, b):
  return (a[0] - b[0], a[1] - b[1])

# Find the transform that changes (d12, d23, d31) to (g12, g23, g31)
# i.e. the transform from our coordinate space to the part 2 coordinate space
def find_transform(d12, d23, d31, g12, g23, g31):
  invert = \
    abs(d12[0]) == abs(g12[1]) and abs(d12[1]) == abs(g12[0]) and \
    abs(d23[0]) == abs(g23[1]) and abs(d23[1]) == abs(g23[0]) and \
    abs(d31[0]) == abs(g31[1]) and abs(d31[1]) == abs(g31[0])

  if invert:
    d12 = (d12[1], d12[0])
    d23 = (d23[1], d23[0])
    d31 = (d31[1], d31[0])

  flip_x = d12[0] == -g12[0] and d23[0] == -g23[0] and d31[0] == -g31[0]
  flip_y = d12[1] == -g12[1] and d23[1] == -g23[1] and d31[1] == -g31[1]

  return Transform(invert, flip_x, flip_y)

def apply_transform(loc, transformation, size):
  x, y = loc
  if transformation.invert:
    x, y = y, x
  if transformation.flip_x:
    x = size - 1 - x
  if transformation.flip_y:
    y = size - 1 - y
  return (x, y)

if __name__ == '__main__':
  main()