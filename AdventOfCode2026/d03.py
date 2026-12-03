import sys
from itertools import product

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()
H = len(INP)
W = len(INP[0])

def partA():
  cnt = 0
  for (x, y) in product(range(H), range(W)):
    if INP[x][y] != '#':
      continue
    for sz in range(2, min(H-x, W-y) + 1):
      a, b = x + (sz - 1), y + (sz - 1)
      if INP[a][b] == '#' and INP[a][y] == '#' and INP[x][b] == '#':
        cnt += 1
  return cnt

def partB():
  cnt = 0
  for (x, y) in product(range(H), range(W)):
    if INP[x][y] != '#':
      continue
    for (a, b) in product(range(x + 1, H), range(y, W)):
      if INP[a][b] != '#':
        continue
      dx, dy = a - x, b - y
      rdx, rdy = -dy, dx
      r2dx, r2dy = -rdy, rdx
      ux, uy = a + rdx, b + rdy
      vx, vy = ux + r2dx, uy + r2dy
      if (0 <= ux < H and 0 <= uy < W and 0 <= vx < H and 0 <= vy < W) and INP[ux][uy] == '#' and INP[vx][vy] == '#':
        cnt += 1
  return cnt

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
