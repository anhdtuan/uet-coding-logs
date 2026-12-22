a = list(map(int, input().split()))
b = list(map(int, input().split()))
asc = not ((len(a) > 1 and a[0] > a[-1]) or (len(b) > 1 and b[0] > b[-1]))
i = j = 0
out = []
while i < len(a) and j < len(b): take_a = a[i] <= b[j] if asc else a[i] >= b[j]; out.append(a[i] if take_a else b[j]); i += int(take_a); j += int(not take_a)
print(*(out + a[i:] + b[j:]))