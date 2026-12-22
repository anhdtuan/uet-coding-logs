a = list(map(int, input().split()))
a[::2] = sorted(a[::2])
print(*a)