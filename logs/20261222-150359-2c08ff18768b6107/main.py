import math
n = int(input())
composite = bytearray(n)
for p in range(2, math.isqrt(n - 1) + 1):
  if not composite[p]: composite[p*p:n:p] = b'\x01' * len(composite[p*p:n:p])
best = current = []
for x in range(4, n):
  current = current + [x] if composite[x] else []
  if len(current) > len(best): best = current
print(', '.join(map(str, best)))