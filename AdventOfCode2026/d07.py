import sys
import re

def lines():
  return [line.strip() for line in sys.stdin]

def parseEqs():
  atPat = re.compile(r'(.+) is at (.+)')
  fromPat = re.compile(r'(.+) is (.+) from (.+)')
  betPat = re.compile(r'(.+) is between (.+) and (.+)')
  eqs = []
  for l in lines():
    if 'is at' in l:
      u, poslit = atPat.search(l).groups()
      x, y = [int(x) for x in poslit.split(',')]
      # u = (x, y)
      eqs.append(([(1, u)], (x, y)))
    elif 'from' in l:
      u, poslit, v = fromPat.search(l).groups()
      x, y = [int(x) for x in poslit.split(',')]
      # u - v = + (x, y)
      eqs.append(([(1, u), (-1, v)], (x, y)))
    else:
      u, v, w = betPat.search(l).groups()
      # u - v/2 - w/2 = 0
      eqs.append(([(1, u), (-1/2, v), (-1/2, w)], (0, 0)))
  return eqs

INP = parseEqs()

def buildMat():
  vrs = set(v for eq in INP for (_, v) in eq[0])
  vr2col = {v: i for i, v in enumerate(vrs)}
  mat = [[0] * (len(vrs) + 2) for _ in range(len(INP))]
  for i, (vs, (x, y)) in enumerate(INP):
    for (ai, v) in vs:
      mat[i][vr2col[v]] = ai
    mat[i][len(vrs)] = x
    mat[i][len(vrs) + 1] = y
  return mat, vr2col

def elim(mat):
  h = len(mat)
  w = len(mat[0])
  vs = w - 2
  rwidx = 0
  for i in range(vs):
    if rwidx >= h:
      break
    l = max(range(rwidx, h), key=lambda j: abs(mat[j][i]))
    if abs(mat[l][i]) < 1e-7:
      continue
    mat[rwidx], mat[l] = mat[l], mat[rwidx]
    piv = mat[rwidx][i]
    for k in range(w):
      mat[rwidx][k] /= piv
    for j in range(h):
      if j == rwidx or abs(mat[j][i]) < 1e-7:
        continue
      li = mat[j][i] / mat[rwidx][i]
      for k in range(w):
        mat[j][k] -= li * mat[rwidx][k]
    rwidx += 1

def solve(tgt):
  mat, vr2col = buildMat()
  elim(mat)
  shovCol = vr2col[tgt]
  for i in range(len(mat)):
    if not abs(mat[i][shovCol]) < 1e-7:
      return tuple(mat[i][len(mat[i])-2:])

def partA():
  x, y = solve('SHOVEL')
  return f'{x:.0f},{y:.0f}'

def partB():
  x, y = solve('X')
  return f'{x:.0f},{y:.0f}'

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
