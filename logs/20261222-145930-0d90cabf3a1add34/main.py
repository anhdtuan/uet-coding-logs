import sys
n, t = map(int, sys.stdin.read().split())
days = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
print(n + [0, 31, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335][t-1] if 1 <= t <= 12 and 1 <= n <= days[t-1] else "invalid")