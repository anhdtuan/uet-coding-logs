a = list(map(int, input().split()))
le = iter(sorted(x for x in a if x % 2 != 0))
print(*[next(le) if x % 2 != 0 else x for x in a])