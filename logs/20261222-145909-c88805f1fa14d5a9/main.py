from collections import Counter
counts = Counter(map(int, input().split()))
print(sum(n - x if n >= x else n for x, n in counts.items()))