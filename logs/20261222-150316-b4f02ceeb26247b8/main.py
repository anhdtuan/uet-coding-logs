import re, sys
numbers = list(map(int, re.findall(r'\d+', sys.stdin.read())))
total = sum(numbers)
average = total / len(numbers) if numbers else 0
print(total, int(average) if average == int(average) else average)