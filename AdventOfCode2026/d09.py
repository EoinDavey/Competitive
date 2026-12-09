import sys
from itertools import product, chain
from collections import defaultdict

MVS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

SYM = {
  'F': (0, 2),
  '7': (1, 2),
  'L': (3, 0),
  'J': (3, 1),
  '|': (2, 3),
  '-': (0, 1),
}

COST= {
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 13,
}

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()
H, W = len(INP), len(INP[0])

def find(p, i):
  if p[i] == i:
    return i
  v = find(p, p[i])
  p[i] = v
  return v

def union(p, u, v):
  p[find(p, u)] = find(p, v)

def con(g, u, v, ufds = None):
  if u in g[v]:
    return
  if ufds:
    union(ufds, u, v)
  g[u].append(v)
  g[v].append(u)

def initG(ufds=None):
  g = defaultdict(list)
  for pt in product(range(H), range(H)):
    x, y = pt
    if INP[x][y] == '#' or INP[x][y] == '.':
      continue
    for mvi in SYM[INP[x][y]]:
      dx, dy = MVS[mvi]
      u = (x + dx, y + dy)
      con(g, pt, u, ufds)
  return g

def nbrs(pt):
  x, y = pt
  if INP[x][y] == '#':
    return []
  pts = []
  for dx, dy in MVS:
    ux, uy = x + dx, y + dy
    if not (0 <= ux < H and 0 <= uy < W) or INP[ux][uy] == '#':
      continue
    pts.append((ux, uy))
  return pts

def open(g, pt, ufds=None):
  op = []
  for ux, uy in nbrs(pt):
    if len(g[(ux, uy)]) == 2:
      continue
    if ufds and find(ufds, pt) == find(ufds, (ux, uy)):
      continue
    op.append((ux, uy))
  return op

def slack(g, pt, ufds=None):
  pdeg = len(open(g, pt, ufds))
  need = 2-len(g[pt]) if INP[pt[0]][pt[1]] != '#' else 0
  return pdeg - need

def score(g):
  scr = 0
  for x, y in product(range(H), range(W)):
    mis = []
    for ux, uy in g[(x, y)]:
      dx, dy = ux - x, uy - y
      mi = MVS.index((dx, dy))
      mis.append(mi)
    for k, v in SYM.items():
      if set(v) == set(mis):
        scr += COST[k] * (1 + x + 1000 * y)
        break
  return scr

def solve(g, ufds=None):
  zsq = [pt for pt in product(range(H), range(W)) if slack(g, pt, ufds) == 0]
  seen = set(zsq)
  while zsq:
    while zsq:
      u = zsq.pop()
      ops = open(g, u, ufds)
      for l in ops:
        con(g, u, l, ufds)
      for v in chain(nbrs(u), *[nbrs(v) for v in ops]):
        if v not in seen and slack(g, v, ufds) == 0:
          seen.add(v)
          zsq.append(v)

    for pt in product(range(H), range(W)):
      if pt not in seen and slack(g, pt, ufds) == 0:
        seen.add(pt)
        zsq.append(pt)

def partA():
  g = initG()
  solve(g)
  return score(g)

def partB():
  ufds = {x: x for x in product(range(H), range(W))}
  g = initG(ufds)
  solve(g, ufds)
  gap = [pt for pt in product(range(H), range(W)) if INP[pt[0]][pt[1]] != '#' and len(g[pt]) != 2]
  if gap:
    con(g, gap[0], gap[1], ufds)
  return score(g)

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
