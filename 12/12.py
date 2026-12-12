#!/usr/bin/env python3

import collections
import dataclasses
import heapq
import sys

@dataclasses.dataclass
class Room:
  id: str
  recursion: list[str]
  walls: set[(int, int)]

  @property
  def size(self): return len(self.recursion)

  @property
  def middle(self): return self.size // 2

STEPS = {
  0: (1, 0),
  1: (0, -1),
  2: (-1, 0),
  3: (0, 1)
}

def main():
  with open(sys.argv[1]) as f:
    rooms = dict(parse(chunk) for chunk in f.read().split('\n\n\n'))

  print(solve(rooms['T'], 2, 9, rooms, {})[0] - 1)

def parse(chunk):
  title, recursion, walls_s = chunk.strip().split('\n\n')
  walls = {(x, y) for y, line in enumerate(walls_s.split('\n')) for x, c in enumerate(line) if c == '#'}
  room_id = title[6]
  return room_id, Room(room_id, recursion.split('\n'), walls)

def solve(room, entrypoint, level, rooms, cache):
  key = (room.id, entrypoint, level)
  cached = cache.get(key)
  if cached is not None:
    return cached

  if level == 0:
    result = solve_mundane(room, entrypoint)
  else:
    result = solve_recursive(room, entrypoint, level, rooms, cache)

  cache[key] = result
  return result

def solve_mundane(room, entrypoint):
  start = entrypoint_to_start(room, entrypoint)
  seen = {start: 0}
  todo = collections.deque([start])
  while todo:
    x, y = todo.popleft()
    for dx, dy in STEPS.values():
      nx, ny = x + dx, y + dy
      if (nx, ny) not in seen and (nx, ny) not in room.walls:
        seen[(nx, ny)] = seen[(x, y)] + 1
        if nx >= 0 and nx < room.size and ny >= 0 and ny < room.size:
          todo.append((nx, ny))

  return {
    0: seen.get((room.size, room.middle), float('inf')),
    1: seen.get((room.middle, -1), float('inf')),
    2: seen.get((-1, room.middle), float('inf')),
    3: seen.get((room.middle, room.size), float('inf'))
  }

def solve_recursive(room, entrypoint, level, rooms, cache):
  start = entrypoint_to_start(room, entrypoint)
  start_step = entrypoint_step(entrypoint)

  seen = {(start, start_step): 0}
  todo = [(0, start, start_step)]

  while todo:
    old_dist, (x, y), last_step = heapq.heappop(todo)
    new_distances = solve(rooms[room.recursion[y][x]], entrypoint_step(last_step), level - 1, rooms, cache)
    for dir, (dx, dy) in STEPS.items():
      nx, ny = x + dx, y + dy

      distance = new_distances[dir]
      if distance == float('inf'):
        continue

      new_distance = old_dist + distance
      if (seen.get(((nx, ny), dir), float('inf'))) > new_distance:
        seen[((nx, ny), dir)] = new_distance
        if nx >= 0 and nx < room.size and ny >= 0 and ny < room.size:
          heapq.heappush(todo, (new_distance, (nx, ny), dir))

  return {
    0: seen.get(((room.size, room.middle), 0), float('inf')),
    1: seen.get(((room.middle, -1), 1), float('inf')),
    2: seen.get(((-1, room.middle), 2), float('inf')),
    3: seen.get(((room.middle, room.size), 3), float('inf'))
  }

def entrypoint_to_start(room, entrypoint):
  match entrypoint:
    case 0: return (room.size - 1, room.middle)
    case 1: return (room.middle, 0)
    case 2: return (0, room.middle)
    case 3: return (room.middle, room.size - 1)

def entrypoint_step(entrypoint):
  match entrypoint:
    case 0: return 2
    case 1: return 3
    case 2: return 0
    case 3: return 1

if __name__ == '__main__':
  main()