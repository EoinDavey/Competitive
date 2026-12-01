import sys
from collections import Counter

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()

def partA():
  a, b, c = [int(x) for (x, _) in Counter(INP).most_common(3)]
  return a * b * c

def partB():
  a, b, c = [int(x) for (x, _) in Counter(INP).most_common()[-3:]]
  return a * b * c

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
