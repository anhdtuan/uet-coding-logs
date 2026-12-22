from collections import Counter
counts = Counter(map(int, input().split()))
print(max((counts[x] + counts[x + 1] for x in counts if x + 1 in counts), default=0))