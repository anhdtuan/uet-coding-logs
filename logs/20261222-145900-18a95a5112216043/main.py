words = [input() for _ in range(4)]
print(*(chr(65 + i) for i in sorted(range(4), key=lambda i: words[i])))