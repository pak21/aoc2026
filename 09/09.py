#!/usr/bin/env python3

import sys

def main():
  with open(sys.argv[1]) as f:
    unprocessed = [l.strip() for l in f.readlines()]

  # Assume a square input
  dim = len(unprocessed)

  board = {(x, y): c for y, row in enumerate(unprocessed) for x, c in enumerate(row) if c != '.'}

  build(board, dim)

  print(print_time(board))

  max_loop_size = (dim * dim) - sum(1 for c in board.values() if c == '#')

  while True:
    if len(board) == dim * dim:
      break

    for y in range(dim):
      for x in range(dim):
        if (x, y) not in board:
          match hypothetical(board, dim, (x, y), max_loop_size):
            case None: pass
            case b: board = b 

  print(print_time(board))

def build(board, dim):
  todo = {(x, y) for y in range(dim) for x in range(dim) if (x, y) not in board}

  done = False
  while not done:
    done = True
    to_remove = set()
    for pos in todo:
      match infer_from_signature(make_sig(board, pos, dim)):
        case None: pass
        case inferred:
          board[pos] = inferred
          to_remove.add(pos)
          done = False
    
    todo -= to_remove

def infer_from_signature(signature):
  # We can infer any piece which has two definitely blocked edges or two definitely connected edges
  match signature:
    case (_, False, _, False) | (True, _, True, _): return '-'
    case (False, _, False, _) | (_, True, _, True): return '|'
    case (_, False, False, _) | (True, _, _, True): return 'F'
    case (False, False, _, _) | (_, _, True, True): return '7'
    case (_, _, False, False) | (True, True, _, _): return 'L'
    case (False, _, _, False) | (_, True, True, _): return 'J'
    case _: return None

def get_with_boundary(board, x, y, dim):
  if x < 0 or x >= dim or y < 0 or y >= dim:
    return '#'

  return board.get((x, y))

BASE_TIMES = {
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 13,
}

def print_time(board):
  return sum(BASE_TIMES[c] * (1 + 1000 * x + y) for (x, y), c in board.items() if c != '#')

def hypothetical(board, dim, start, max_loop_size):
  valid = {p: is_valid(board, dim, start, p, max_loop_size) for p in find_possibilities(board, dim, start)}
  valid_keys = [p for p, v in valid.items() if v]

  return valid[valid_keys[0]] if len(valid_keys) == 1 else None

def find_possibilities(board, dim, start):
  match make_sig(board, start, dim):
    # Anything with 0 or 1 empty edges will already have been filled in 
    # Anything with 2 definitely connected or 2 definitely blocked edges will already have been filled in

    # We need to enumerate the cases with 1 definitely connected edge and 1 definitely blocked edge
    case (None, None, False, True): return {'|', 'F'}
    case (None, None, True, False): return {'-', 'J'}
    case (None, False, None, True): return {'F', '7'}
    case (None, False, True, None): return {'-', '7'}
    case (None, True, None, False): return {'L', 'J'}
    case (None, True, False, None): return {'|', 'L'}
    case (False, None, None, True): return {'|', '7'}
    case (False, None, True, None): return {'7', 'J'}
    case (False, True, None, None): return {'|', 'J'}
    case (True, None, None, False): return {'-', 'L'}
    case (True, None, False, None): return {'F', 'L'}
    case (True, False, None, None): return {'-', 'F'}

    # Anything with 3 or 4 empty edges will never form a loop so we return an empty set to skip processing
    case _: return set()

def is_valid(board, dim, start, possibility, max_loop_size):
  board2 = board.copy()
  board2[start] = possibility

  build(board2, dim)

  match loop_finder(board2, start):
    # No loop => still valid
    case None: return board2 
    
    # Max size loop => problem solved
    case size if size == max_loop_size: return board2 
    
    # Anything else => invalid
    case _: return None

def loop_finder(board, start):
  seen = {start}
  todo = [start]
  while todo:
    current = todo.pop()
    match board.get(current):
      # Went onto an empty trace => not going to be a loop
      case None: return None

      case '-': steps = [(1, 0), (-1, 0)]
      case '|': steps = [(0, -1), (0, 1)]
      case 'F': steps = [(1, 0), (0, 1)]
      case '7': steps = [(-1, 0), (0, 1)]
      case 'L': steps = [(1, 0), (0, -1)]
      case 'J': steps = [(0, -1), (-1, 0)]

    for next_pos in [(current[0] + dx, current[1] + dy) for dx, dy in steps]:
      if next_pos not in seen:
        seen.add(next_pos)
        todo.append(next_pos)

  return len(seen)

ALLOW_FROM_RIGHT = {
  None: None,
  '#': False,
  '|': False,
  '-': True,
  'F': False,
  '7': True,
  'L': False,
  'J': True,
}

ALLOW_FROM_TOP = {
  None: None,
  '#': False,
  '-': False,
  '|': True,
  'F': True,
  '7': True,
  'L': False,
  'J': False,
}

ALLOW_FROM_LEFT = {
  None: None,
  '#': False,
  '-': True,
  '|': False,
  'F': True,
  '7': False,
  'L': True,
  'J': False,
}

ALLOW_FROM_BOTTOM = {
  None: None,
  '#': False,
  '-': False,
  '|': True,
  'F': False,
  '7': False,
  'L': True,
  'J': True,
}

def make_sig(board, pos, dim):
  neighbours = tuple(get_with_boundary(board, pos[0] + dx, pos[1] + dy, dim) for dx, dy in [(1, 0), (0, -1), (-1, 0), (0, 1)])

  return (
    ALLOW_FROM_RIGHT[neighbours[0]],
    ALLOW_FROM_TOP[neighbours[1]],
    ALLOW_FROM_LEFT[neighbours[2]],
    ALLOW_FROM_BOTTOM[neighbours[3]]
  )

if __name__ == '__main__':
  main()