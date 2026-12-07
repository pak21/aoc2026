#!/usr/bin/env python3

import dataclasses
import sys

import sympy

@dataclasses.dataclass(frozen=True)
class Location:
  x: int
  y: int

@dataclasses.dataclass(frozen=True)
class Fixed:
  location: Location

@dataclasses.dataclass(frozen=True)
class Offset:
  offset_from: str
  offset: Location

@dataclasses.dataclass(frozen=True)
class Between:
  a: str
  b: str

def main():
  with open(sys.argv[1]) as f:
    clues = [parse(l.strip()) for l in f.readlines()]

  variables = {}
  equations = [item for sublist in (convert(lhs, rhs, variables) for lhs, rhs in clues) for item in sublist]
  all_vars = [v for sublist in variables.values() for v in sublist]

  solution = dict(zip(all_vars, sympy.linsolve(equations, all_vars).args[0]))

  dump(solution, variables, 'SHOVEL')
  dump(solution, variables, 'X')

def parse(clue):
  words = clue.split()

  match len(words):
    case 4: return words[0], Fixed(Location(*(int(i) for i in words[3].split(','))))
    case 5: return words[0], Offset(words[4], Location(*(int(i) for i in words[2].split(','))))
    case 6: return words[0], Between(words[3], words[5])

def convert(lhs, rhs, variables):
  x_var, y_var = ensure(variables, lhs)

  match rhs:
    case Fixed(loc):
      return sympy.Eq(x_var, loc.x), sympy.Eq(y_var, loc.y)
    case Offset(offset_from, offset):
      x_from, y_from = ensure(variables, offset_from)
      return sympy.Eq(x_var, x_from + offset.x), sympy.Eq(y_var, y_from + offset.y)
    case Between(a, b):
      x_a, y_a = ensure(variables, a)
      x_b, y_b = ensure(variables, b)
      return sympy.Eq(x_var, (x_a + x_b) / 2), sympy.Eq(y_var, (y_a + y_b) / 2)

def ensure(variables, v):
  if v not in variables:
    variables[v] = sympy.symbols(f'{v}_x {v}_y')

  return variables[v]

def dump(solution, variables, name):
  xs = variables[name]
  print(f'{name} = {solution[xs[0]]},{solution[xs[1]]}')

if __name__ == '__main__':
  main()