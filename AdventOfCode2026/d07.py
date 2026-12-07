import sys
import re

AT_PAT = re.compile(r'(.+) is at (.+)')
FROM_PAT = re.compile(r'(.+) is (.+) from (.+)')
BET_PAT = re.compile(r'(.+) is between (.+) and (.+)')

def lines():
  return [line.strip() for line in sys.stdin]

def parseEqs():
  eqs = []
  for l in lines():
    if m := AT_PAT.search(l):
      u, poslit = m.groups()
      x, y = [int(x) for x in poslit.split(',')]
      # u = (x, y)
      eqs.append(([(1, u)], (x, y)))
    elif m := FROM_PAT.search(l):
      u, poslit, v = m.groups()
      x, y = [int(x) for x in poslit.split(',')]
      # u - v = + (x, y)
      eqs.append(([(1, u), (-1, v)], (x, y)))
    else:
      u, v, w = BET_PAT.search(l).groups()
      # u - v/2 - w/2 = 0
      eqs.append(([(1, u), (-1/2, v), (-1/2, w)], (0, 0)))
  return eqs

def buildMat(eqs):
  vrs = set(v for eq in eqs for (_, v) in eq[0])
  vr2col = {v: i for i, v in enumerate(vrs)}
  mat = [[0] * (len(vrs) + 2) for _ in range(len(eqs))]
  for i, (vs, (x, y)) in enumerate(eqs):
    for (ai, v) in vs:
      mat[i][vr2col[v]] = ai
    mat[i][len(vrs)] = x
    mat[i][len(vrs) + 1] = y
  return mat, vr2col

def z(x):
  return abs(x) < 1e-7

def elim(mat):
  h = len(mat)
  w = len(mat[0])
  vs = w - 2
  rwidx = 0
  for i in range(vs):
    if rwidx >= h:
      break
    l = max(range(rwidx, h), key=lambda j: abs(mat[j][i]))
    if z(mat[l][i]):
      continue
    mat[rwidx], mat[l] = mat[l], mat[rwidx]
    piv = mat[rwidx][i]
    for k in range(w):
      mat[rwidx][k] /= piv
    for j in range(h):
      if j == rwidx or z(mat[j][i]):
        continue
      li = mat[j][i]
      for k in range(w):
        mat[j][k] -= li * mat[rwidx][k]
    rwidx += 1
  solns = [None] * vs
  for i in range(h):
    nzCols = [j for j in range(vs) if not z(mat[i][j])]
    if len(nzCols) != 1:
      continue
    solns[nzCols[0]] = tuple(mat[i][vs:])
  return solns

INP = parseEqs()
MAT, VR2COL = buildMat(INP)
SOLNS = elim(MAT)

def partA():
  x, y = SOLNS[VR2COL['SHOVEL']]
  return f'{x:.0f},{y:.0f}'

def partB():
  x, y = SOLNS[VR2COL['X']]
  return f'{x:.0f},{y:.0f}'

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
