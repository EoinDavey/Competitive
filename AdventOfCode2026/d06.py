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

ONE_TGT = (47, 30)
TWO_TGT = (29, 59)
THREE_TGT = (56, 35)

def partB():
  # We have all coords in an Assigned Space (A)

  # We also have Real space (R). We are looking only for the linear part M of an affine map from A to R.
  # f: A ⇒ R. f x = Mx + C
  # we can use that f(A₁) - f(A₂) = MA₁ - MA₂ = M(A₁ - A₂)
  #                 f(A₁) - f(A₃) = MA₁ - MA₃ = M(A₁ - A₃)
  # We know f(A₁), f(A₂), f(A₃).

  # We know how M maps two linearly independent vectors in assigned space so we should know M.
  # In order to write down M we need how it acts on the standard basis of A space.

  # We can write A₁ - A₂ and A₁ - A₃ in standard basis coordinates with change-of-basis matrix B
  # A₁ - A₂ = α₁u₁ + β₁u₂ where B[1 0]T = [α₁, β₁]
  # A₁ - A₃ = α₂u₁ + β₂u₂ where B[0 1]T = [α₂, β₂]
  # so we can compute B⁻¹
  # u₁ = γ₁(A₁ - A₂) + δ₁(A₁ - A₃)
  # u₂ = γ₂(A₁ - A₂) + δ₂(A₁ - A₃)

  #Mu₁ = γ₁M(A₁ - A₂) + δ₁M(A₁ - A₃)
  #Mu₂ = γ₂M(A₁ - A₂) + δ₂M(A₁ - A₃)

  # B[1 0]T = d12
  # B[0 1]T = d13
  # ∴ B = | d12[0]  d13[0] |
  #       | d12[1]  d13[1] |

  # ∴ B⁻¹ = 1/                        | d13[1]  -d13[0] |
  #       d12[0]d13[1]-d13[0]d12[1]   | -d12[1]  d12[0] |
  #      = 1/det(B)  | d13[1]  -d13[0] |
  #                  | -d12[1]  d12[0] |
  #
  # ∴ [γ₁, δ₁] = 1/det(b)[d13[1], -d12[1]]
  #   [γ₂, δ₂] = 1/det(b)[-d13[0], d12[0]]

  ivc = {v: k for k, v in COORDS.items()}
  a1 = ivc[1]
  a2 = ivc[2]
  a3 = ivc[3]

  d12 = (a1[0] - a2[0], a1[1] - a2[1])
  d13 = (a1[0] - a3[0], a1[1] - a3[1])

  detB = d12[0] * d13[1] - d13[0] * d12[1]
  g1, del1, g2, del2 = d13[1], -d12[1], -d13[0], d12[0]

  mA1A2 = (ONE_TGT[0] - TWO_TGT[0], ONE_TGT[1] - TWO_TGT[1])
  mA1A3 = (ONE_TGT[0] - THREE_TGT[0], ONE_TGT[1] - THREE_TGT[1])

  mu1 = ((g1 * mA1A2[0] + del1 * mA1A3[0]) // detB, (g1 * mA1A2[1] + del1 * mA1A3[1]) // detB)
  mu2 = ((g2 * mA1A2[0] + del2 * mA1A3[0]) // detB, (g2 * mA1A2[1] + del2 * mA1A3[1]) // detB)

  m = lambda pt: (pt[0] * mu1[0] + pt[1] * mu2[0], pt[0] * mu1[1] + pt[1] * mu2[1])
  ma1 = m(a1)

  c = (ONE_TGT[0] - ma1[0], ONE_TGT[1] - ma1[1])

  f = lambda pt: (lambda m: (m[0] + c[0], m[1] + c[1]))(m(pt))

  res = f(ivc[2026])
  return f'{res[0]},{res[1]}'

print(f'Part A: {partA()}')
print(f'Part B: {partB()}')
