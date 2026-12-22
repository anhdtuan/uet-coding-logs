a = list(map(int, input().split()))
c = [0] + [i for i in range(1, len(a)) if a[i] < a[i-1]] + [len(a)]
d = [a[x:y] for x, y in zip(c, c[1:])]
print(*max(d, key=len))