s = input().strip()
print(min([int(s)] + [int(s[:i] + s[j] + s[i+1:j] + s[i] + s[j+1:]) for i in range(len(s)) for j in range(i+1, len(s))]))