s = input().strip()
k = int(input().strip())

remove = len(s) - k
stack = []

for ch in s:
    while stack and remove > 0 and stack[-1] < ch:
        stack.pop()
        remove -= 1
    stack.append(ch)

print("".join(stack[:k]))
