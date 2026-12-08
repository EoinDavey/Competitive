from math import sqrt

EPS = 1e-7
SEED = input().split(' ')[1]
START = int(input().split(' ')[-1])
LENGTH = int(input().split(' ')[-1])

def slvIdx(i):
  k = len(SEED)
  if i <= k:
    return SEED[i - 1]
  c = 2 * i - 2 * k - 2
  b = 0.5 * (1 + sqrt(1 + 4 * c))
  blk = int(b + EPS)
  bs = k + 1 + (blk * (blk - 1)) // 2
  bidx = i - bs
  src = 2 * blk - 1 - bidx
  return slvIdx(src)

def solve(p, ln):
  return ''.join(slvIdx(i) for i in range(p, p + ln))

def partA():
  return solve(START, LENGTH)

def partB():
  return solve(START + 10**14, LENGTH)

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
