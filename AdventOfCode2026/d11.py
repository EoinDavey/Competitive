import sys
import re
from operator import add, sub, lt, gt
from functools import partial

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()

def parse():
  pat = re.compile(r'acc = (.*) ([+-]) ([^\s]+)(?: if acc ([<>]) (.*))?')
  insts = []
  for l in INP:
    a, op, c, comp, v = pat.search(l).groups()
    f = fi = None
    if op == '+':
      f = partial(add, int(c))
      fi = partial(add, -int(c))
    else:
      f = partial(sub, int(a))
      fi = f
    cf = partial(lt if comp == '>' else gt, int(v)) if comp else None
    insts.append((f, fi, cf))
  return insts

def partA():
  ops = parse()
  x = 2026
  for (op, _, cf) in ops:
    if cf and not cf(x):
      continue
    x = op(x)
  return x

def capsat(rng, f):
  lb, ub = rng
  if f(lb) and f(ub):
    return rng
  if not (f(lb) or f(ub)):
    return None

  lv = f(lb)
  l, r = lb, ub
  while l < r:
    md = (l + r + 1) // 2
    if f(md) == lv:
      l = md
    else:
      r = md - 1
  return (lb, l) if lv else (l + 1, ub)

def mrgRngs(rngs):
  rngs.sort()
  o = []
  l, r = rngs[0]
  for (ul, ur) in rngs:
    if ul <= r + 1:
      r = max(r, ur)
    else:
      o.append((l, r))
      l, r = ul, ur
  o.append((l, r))
  return o

def rngApply(r, op):
  o = (op(r[0]), op(r[1]))
  return (o[1], o[0]) if o[1] < o[0] else o

def partB():
  insts = parse()

  rngs = [(2026, 2026)]
  for _, op, cf in insts[::-1]:
    if not cf:
      rngs = [rngApply(r, op) for r in rngs]
    else:
      nrngs = []
      for r in rngs:
        nopr = capsat(r, lambda x: not cf(x))
        opr = capsat(r, lambda x: cf(op(x)))
        if nopr:
          nrngs.append(nopr)
        if opr:
          nrngs.append(rngApply(opr, op))
      rngs = mrgRngs(nrngs)
  return sum(y - x + 1 for (x, y) in rngs)

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
