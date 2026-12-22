import re, sys, struct
numbers = list(map(int, re.findall(r'[-+]?\d+', sys.stdin.read())))
total = sum(numbers)
average = struct.unpack('f', struct.pack('f', total / len(numbers)))[0] if numbers else 0
print(total, format(average, 'g') if numbers else '-nan')