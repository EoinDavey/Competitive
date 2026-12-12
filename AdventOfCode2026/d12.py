import sys
import re
from heapq import heappush, heappop

TOP,BOT,LFT,RGT=range(4)
DIRS = [TOP, BOT, LFT, RGT]
FLIP = [BOT, TOP, RGT, LFT]
MVS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()

def parse():
  roompat = re.compile('Room "(.*)":')
  li = 0
  rms = {}
  while li < len(INP):
    roomChar = roompat.match(INP[li]).groups()[0]
    li += 2
    recRows = []
    while li < len(INP) and INP[li] != '':
      recRows.append(INP[li])
      li += 1
    li += 1
    munRows = []
    while li < len(INP) and INP[li] != '':
      munRows.append(INP[li])
      li += 1
    li += 2
    rms[roomChar] = (recRows, munRows)
  return rms

def nbrs(grd, u, xCsts):
  side, (x, y) = u
  n = []
  for d in DIRS:
    if d == side:
      continue
    if (c := xCsts[grd[x][y]][side][d]) != None:
      n.append(((d, (x, y)), c))
  dx, dy = MVS[side]
  ux, uy = x + dx, y + dy
  if (0 <= ux < len(grd) and 0 <= uy < len(grd[0])) and grd[ux][uy] != '#':
    n.append(((FLIP[side], (ux, uy)), 1))
  return n

def djk(grd, u, xCsts):
  d = {u: 0}
  q = [(0, u)]
  while q:
    du, u = heappop(q)
    if du > d[u]:
      continue
    for v, c in nbrs(grd, u, xCsts):
      dv = du + c
      if (pv := d.get(v, None)) != None and pv <= dv:
        continue
      d[v] = dv
      heappush(q, (dv, v))
  return d

def buildCrossCosts(grd, xCsts):
  h, w = len(grd), len(grd[0])
  us = {
    TOP: (0, w // 2),
    BOT: (h - 1, w // 2),
    LFT: (h // 2, 0),
    RGT: (h // 2, w - 1),
  }
  ds = [djk(grd, (d, us[d]), xCsts) for d in DIRS]
  csts = {
      (d1, d2): ds[d1].get((d2, us[d2]), None)
        for d1 in DIRS for d2 in DIRS
  }
  return csts

def partA():
  rms = parse()
  zc = [[0]*len(DIRS) for _ in range(len(DIRS))]
  zCsts = {'.': zc, '#': zc}

  kc = {sym: buildCrossCosts(m, zCsts) for sym, (_, m) in rms.items()}
  xCsts = {sym: [[kc[sym].get((d1, d2), None) for d2 in DIRS] for d1 in DIRS] for sym in kc}
  for _ in range(9):
    kc = {sym: buildCrossCosts(r, xCsts) for sym, (r, _) in rms.items()}
    xCsts = {sym: [[kc[sym].get((d1, d2), None) for d2 in DIRS] for d1 in DIRS] for sym in kc}
  return kc['T'][LFT,RGT]

print(f'Part A: {partA()}')
