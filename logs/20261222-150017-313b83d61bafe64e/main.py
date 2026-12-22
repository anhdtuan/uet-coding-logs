from bisect import bisect_right
a = list(map(int, input().split()))
tails = []
indices = []
prev = [-1] * len(a)
for i, x in enumerate(a): k = bisect_right(tails, x); prev[i] = indices[k-1] if k elels-1; tails[k:k+1] = [x]; indices[k:k+1] = [i]
res = []
i = indices.pop() if indices else -1
while i != -1: res.append(a[i]); i = prev[i]
print(*res[::-1])