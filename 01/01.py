#!/usr/bin/env python3

import sys
import collections
import functools
import operator

with open(sys.argv[1]) as f:
   c = collections.Counter(int(x.strip()) for x in f.readlines())
   s = sorted(c, key=c.get)
   print(functools.reduce(operator.mul, s[-3:]))
   print(functools.reduce(operator.mul, s[:3]))
