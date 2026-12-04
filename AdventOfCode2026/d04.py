import sys

def lines():
  return [line.strip() for line in sys.stdin]

INP = lines()

def solv(s):
  for l in range(1, len(s) + 1):
    msk = list(s[:l])
    fail = False
    for i in range(len(s)):
      if s[i] == '?' or msk[i % len(msk)] == s[i]:
        continue
      if msk[i % len(msk)] == '?':
        msk[i % len(msk)] = s[i]
        continue
      fail = True
      break
    if not fail:
      return len(msk)

def partA():
  return sum(solv(l) for l in INP)

def partB():
  return solv(''.join(INP))

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
