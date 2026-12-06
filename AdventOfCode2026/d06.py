import sys
from collections import defaultdict
from itertools import product

def lines():
  return [line.strip() for line in sys.stdin]

def parseAdj():
  g = defaultdict(list)
  for l in lines():
    ulit, rest = l.split('-')
    u = int(ulit)
    vs = [int(v) for v in rest.split(',')]
    for v in vs:
      g[u].append(v)
      g[v].append(u)
  return g

G = parseAdj()

def buildSquare():
  crnr = [u for u, vs in G.items() if len(vs) == 2][0]
  frntr = [crnr]
  seen = set(frntr)
  coords = {(0, 0): crnr}
  diag = 0
  ofst = 0
  while frntr:
    nf = []
    diag += 1
    for u in frntr:
      nvs = []
      for v in G[u]:
        if v in seen:
          continue
        seen.add(v)
        nvs.append(v)
      nvs.sort(key=lambda x: len(G[x]))
      nf.extend(nvs)
    if len(nf) < len(frntr):
      ofst += 1
    for i, v in enumerate(nf):
      coords[(ofst + i, diag - (ofst + i))] = v
    frntr = nf
  sz = (diag + 1) // 2
  return coords, sz

COORDS, SZ = buildSquare()
assert(SZ % 2 == 1)

def partA():
  return COORDS[(SZ // 2, SZ // 2)]

def rot90(pt):
  x, y = pt
  cx, cy = SZ // 2, SZ // 2
  dx, dy = x - cx, y - cy
  rdx, rdy = -dy, dx
  rx, ry = cx + rdx, cy + rdy
  return rx, ry

def flip(pt):
  x, y = pt
  return y, x

ONE_TGT = (47, 30)
TWO_TGT = (29, 59)
THREE_TGT = (56, 35)

def partB():
  ivc = {v: k for k, v in COORDS.items()}
  rot180 = lambda pt: rot90(rot90(pt))
  rot270 = lambda pt: rot90(rot180(pt))
  rots = [lambda pt: pt, rot90, rot180, rot270]
  d4 = rots + [(lambda rot: lambda pt: flip(rot(pt)))(r) for r in rots]
  oneC = ivc[1]
  twoC = ivc[2]
  threeC = ivc[3]
  for act in d4:
    newOne = act(oneC)
    aff = (ONE_TGT[0] - newOne[0], ONE_TGT[1] - newOne[1])
    newTwo = act(twoC)
    slid2 = (aff[0] + newTwo[0], aff[1] + newTwo[1])
    if slid2 != TWO_TGT:
      continue
    newThree = act(threeC)
    slid3 = (aff[0] + newThree[0], aff[1] + newThree[1])
    if slid3 != THREE_TGT:
      continue
    tgtC = ivc[2026]
    u = act(tgtC)
    v = (u[0] + aff[0], u[1] + aff[1])
    return f'{v[0]},{v[1]}'

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
