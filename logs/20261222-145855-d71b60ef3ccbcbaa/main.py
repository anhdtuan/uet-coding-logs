import ast
from bisect import bisect_right, insort
nums = ast.literal_eval(input())
m = int(input())
prefix = 0
best = 0
seen = []
for x in nums:
  prefix = (prefix + x) % m
  j = bisect_right(seen, prefix)
  best = max(best, prefix, (prefix - seen[j]) % m if j < len(seen) else 0)
  insort(seen, prefix)
print(best)