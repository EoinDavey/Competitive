import sys
from collections import namedtuple,defaultdict,deque
from itertools import product
from heapq import heappop, heappush
from functools import reduce

INF = 10**9

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()

Graph = namedtuple('Graph', ('h', 'w', 'brd'))

MVS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def nbrs(g, pt):
  n = [(pt[0] + dx, pt[1] + dy) for (dx, dy) in MVS]
  return [(ux, uy) for (ux, uy) in n if 0 <= ux < g.h and 0 <= uy < g.w and g.brd[ux][uy] != '#']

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
  return [Graph(len(reg), len(reg[0]), reg) for reg in regs]

def bfs(g, *us):
  d = defaultdict(lambda: INF)
  q = deque(us)
  for u in us:
    d[u] = 0
  while q:
    u = q.popleft()
    du = d[u]
    for v in nbrs(g, u):
      if v in d:
        continue
      d[v] = du + 1
      q.append(v)
  return d

def find(g, k):
  return [(x, y) for (x, y) in product(range(g.h), range(g.w)) if g.brd[x][y] == k]

def slvA(g):
  sd = bfs(g, *find(g, 'S'))
  rbs = find(g, '@')
  return sum(sd[r] for r in find(g, '@'))

def shft(g, u, mv):
  x, y = u
  dx, dy = mv
  v = (x + dx, y + dy)
  return v if v in nbrs(g, u) else u

def slvB(g):
  ss = find(g, 'S')
  sd = bfs(g, *ss)

  def h(u):
    return max(sd[r] for r in u)

  s = tuple(find(g, '@'))
  dhs = 0 + h(s)
  q = [(dhs, s)]

  d = defaultdict(lambda: INF)
  d[s] = dhs
  while q:
    c, u = heappop(q)
    dhu = d[u]
    if c > dhu:
      continue
    du = dhu - h(u)
    if h(u) == 0:
      return du
    for mv in MVS:
      v = tuple(shft(g, r, mv) for r in u)
      dhv = (du + 1) + h(v)
      if d[v] <= dhv:
        continue
      d[v] = dhv
      heappush(q, (dhv, v))
  return INF

def partA():
  return reduce(lambda x,y: x * y, [slvA(g) for g in initGs()])

def partB():
  return reduce(lambda x,y: x * y, [slvB(g) for g in initGs()])

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
