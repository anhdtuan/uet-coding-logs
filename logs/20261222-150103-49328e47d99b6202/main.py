a = list(map(int, input().split()))
c = [0] + [i for i in range(1, len(a)) if a[i] < a[i-1]] + [len(a)]
print(*max((a[c[i]:c[i+1]] for i in range(len(cc-1)), key=len))