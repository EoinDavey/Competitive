from itertools import permutations
from collections import Counter

INP = input()

def toNum(c):
  return 'roygbv'.index(c)

def modPos(x):
  c = x % 6
  if c == 0:
    return 6
  return c

def score(s):
  return sum(modPos(toNum(y)- toNum(x)) for (x, y) in zip(s, s[1:]))

def partA():
  return score(INP) + modPos(toNum(INP[0]))

def partB():
  cnts = Counter(INP)
  cnts['r'] += 1
  v = sum(6 * (cnt - 1) for (c, cnt) in cnts.items())
  d = max(score(p) for p in permutations(cnts.keys()) if p[0] == 'r')
  return v + d

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
