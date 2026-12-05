import re
from itertools import product

def to_op(b):
  if b == 'bksp':
    return lambda x: x // 10
  elif b == 'oct':
    return lambda x: int(format(x, 'o'))
  elif b[0] == '*':
    v = int(b[1:])
    return lambda x: x * v
  elif b[0] == '/':
    v = int(b[1:])
    return lambda x: x // v
  elif '->' in b:
    u, v = b.split('->')
    assert(len(u) == 1 and len(v) == 1)
    return lambda x: int(str(x).replace(u, v))
  assert(len(b) == 1)
  v = int(b)
  return lambda x: 10 * x + v

def parse():
  bs = re.findall('\[([^\[\]]*)\]', input())
  return [to_op(b) for b in bs]

INP = parse()

def partA():
  return sum(set(op3(op2(op1(0))) for op1, op2, op3 in product(INP, INP, INP)))

def partB():
  q = [0]
  seen = set(q)
  while q:
    u = q.pop()
    for op in INP:
      v = op(u)
      if v in seen or v >= 10**4:
        continue
      seen.add(v)
      q.append(v)
  return sum(seen)

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
