import sys
from collections import deque
from heapq import heappop, heappush
from functools import reduce

INF = 10**9

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()

MVS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def to1d(g, x, y):
  return x * len(g[0]) + y

def to2d(g, p):
  return p // len(g[0]), p % len(g[0])

def nbrs(g, pt):
  w, h = len(g), len(g[0])
  x, y = to2d(g, pt)
  n = [(x + dx, y + dy) for (dx, dy) in MVS]
  return [to1d(g, ux, uy) for (ux, uy) in n if 0 <= ux < len(g) and 0 <= uy < len(g[0]) and g[ux][uy] != '#']

def initGs():
  regs = []
  reg = []
  for ln in INP:
    if ln:
      reg.append(ln)
      continue
    regs.append(reg)
    reg = []
  regs.append(reg)
  return regs

def bfs(g, *us):
  h, w = len(g), len(g[0])
  d = [INF] * (h * w)
  q = deque(us)
  for u in us:
    d[u] = 0
  while q:
    u = q.popleft()
    du = d[u]
    for v in nbrs(g, u):
      if d[v] != INF:
        continue
      d[v] = du + 1
      q.append(v)
  return d

def find(g, k):
  return [to1d(g, x, y) for x in range(len(g)) for y in range(len(g[0])) if g[x][y] == k]

def slvA(g):
  h, w = len(g), len(g[0])
  sd = bfs(g, *find(g, 'S'))
  rbs = find(g, '@')
  return sum(sd[r] for r in find(g, '@'))

def shft(g, u, mv):
  x, y = to2d(g, u)
  vx, vy = (x+mv[0],y+mv[1])
  return to1d(g, vx, vy) if 0<=vx<len(g) and 0 <= vy < len(g[0]) and g[vx][vy] != '#' else u

def slvB(g):
  ss = find(g, 'S')
  h, w = len(g), len(g[0])
  sd = bfs(g, *ss)

  nxt = [[shft(g, to1d(g, x, y), mv) for mv in MVS] for x in range(h) for y in range(w)]

  def h(u):
    return max(sd[r] for r in u)

  s = tuple(find(g, '@'))
  dhs = 0 + h(s)
  q = [(dhs, h(s), s)]

  d = {s: 0}
  while q:
    dhu, hu, u = heappop(q)
    du = dhu - hu
    if du > d.get(u, INF):
      continue
    for i in range(len(MVS)):
      v = tuple(nxt[r][i] for r in u)
      if v == u:
        continue
      dv = du + 1
      if d.get(v, INF) <= dv:
        continue
      hv = h(v)
      if hv == 0:
        return dv
      dhv = dv + hv
      d[v] = dv
      heappush(q, (dhv, hv, v))
  return INF

def partA():
  return reduce(lambda x,y: x * y, [slvA(g) for g in initGs()])

def partB():
  return reduce(lambda x,y: x * y, [slvB(g) for g in initGs()])

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
