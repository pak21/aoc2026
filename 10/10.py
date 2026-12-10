#!/usr/bin/env python3

import collections
import dataclasses
import functools
import heapq
import operator
import sys

STEPS = [(1, 0), (0, -1), (-1, 0), (0, 1)]

@dataclasses.dataclass
class Region:
  crystals: set[tuple[int, int]]
  robots: set[tuple[int, int]]
  shelters: set[tuple[int, int]]

def main():
  with open(sys.argv[1]) as f:
    regions = [parse_region(r) for r in f.read().split('\n\n')]

  print(*(functools.reduce(operator.mul, part) for part in zip(*(solve(region) for region in regions))))

def parse_region(region_text):
  crystals = set()
  robots = set()
  shelters = set()

  for y, line in enumerate(region_text.strip().split('\n')):
    for x, c in enumerate(line):
      match c:
        case '#': crystals.add((x, y))
        case '@': robots.add((x, y))
        case 'S': shelters.add((x, y))
        case '.': pass

  return Region(crystals, robots, shelters)

def solve(region):
  min_dists = preprocess(region)

  part1 = sum(min_dists[robot] for robot in region.robots)
  part2 = solve_astar(region, min_dists)

  return part1, part2

def preprocess(region):
  seen = {shelter: 0 for shelter in region.shelters}
  todo = collections.deque(region.shelters)

  while todo:
    current = todo.popleft()

    for dx, dy in STEPS:
      nx, ny = current[0] + dx, current[1] + dy
      if (nx, ny) not in region.crystals and (nx, ny) not in seen:
        seen[(nx, ny)] = seen[current] + 1
        todo.append((nx, ny))

  return seen

def solve_astar(region, min_dists):
  seen = {frozenset(region.robots)}
  todo = [(heuristic(region.robots, min_dists), 0, region.robots)]

  best = 1000000
  while todo:
    est, moves, robots = heapq.heappop(todo)
    if est >= best:
      break

    if all(robot in region.shelters for robot in robots):
      best = min(best, moves)
      continue

    for dx, dy in STEPS:
      new_robots = set()
      for robot in robots:
        nx, ny = robot[0] + dx, robot[1] + dy
        if (nx, ny) in region.crystals:
          new_robots.add(robot)
        else:
          new_robots.add((nx, ny))

      frozen_new_robots = frozenset(new_robots)
      if frozen_new_robots not in seen:
          seen.add(frozen_new_robots)
          heapq.heappush(todo, (moves + 1 + heuristic(new_robots, min_dists), moves + 1, new_robots))

  return best

def heuristic(robots, min_dists):
  return max(min_dists[robot] for robot in robots)

if __name__ == '__main__':
  main()