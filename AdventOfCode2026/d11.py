import sys
import re
from operator import add, sub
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
    cf = (comp, int(v)) if comp else None
    insts.append((f, fi, cf))
  return insts

def evBnd(c, x):
  op, b = c
  return x > b if op == '>' else x < b

def partA():
  ops = parse()
  x = 2026
  for (op, _, cf) in ops:
    if cf and not evBnd(cf, x):
      continue
    x = op(x)
  return x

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

def inv(cf):
  op, b = cf
  return ('<', b+1) if op == '>' else ('>', b - 1)

def capsat(rng, f, fi, cf):
  lb, ub = rng
  evl = evBnd(cf, fi(lb))
  evu = evBnd(cf, fi(ub))
  if evl and evu:
    return rng
  if not (evl or evu):
    return None
  _, b = cf
  return (lb, f(b)-1) if evl else (f(b) + 1, ub)

def rngApply(r, op):
  o = (op(r[0]), op(r[1]))
  return (o[1], o[0]) if o[1] < o[0] else o

def partB():
  insts = parse()

  id = lambda x: x
  rngs = [(2026, 2026)]
  for f, fi, cf in insts[::-1]:
    if not cf:
      rngs = [rngApply(r, fi) for r in rngs]
    else:
      nrngs = []
      for r in rngs:
        nopr = capsat(r, id, id, inv(cf))
        opr = capsat(r, f, fi, cf)
        if nopr:
          nrngs.append(nopr)
        if opr:
          nrngs.append(rngApply(opr, fi))
      rngs = mrgRngs(nrngs)
  return sum(y - x + 1 for (x, y) in rngs)

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
