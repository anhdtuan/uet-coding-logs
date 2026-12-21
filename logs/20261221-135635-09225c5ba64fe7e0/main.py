a = input().split()
n = len(a)
for i in range(n):
  for j in range(i + 1, n):
    if len(a[i]) > len(a[j]) or (len(a[i]) == len(a[j]) and a[i] > a[j]):
      a[i], a[j] = a[j], a[i]
print(*a)