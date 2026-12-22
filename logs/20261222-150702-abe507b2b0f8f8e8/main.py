a = list(map(int, input().split()))
k = int(input())
s = iter(sorted(x for x in a if len(str(abs(x))) == k))
print(*[next(s) if len(str(abs(x))) == k else x for x in a])