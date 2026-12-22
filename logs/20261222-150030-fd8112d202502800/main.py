from bisect import bisect_right
a = list(map(int, input().split()))
t = []
q = [-1]
p = [-1] * len(a)
for i, x in enumerate(a): k = bisect_right(t, x); p[i] = q[k]; t[k:k+1] = [x]; q[k+1:k+2] = [i]
r = []
i = q.pop()
while i != -1: r.append(a[i]); i = p[i]
print(*r[::-1])