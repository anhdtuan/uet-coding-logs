import ast
a = ast.literal_eval(input())
candidate, count = None, 0
for x in a: candidate, count = (x, 1) if count == 0 else (candidate, count + (1 if x == candidate else -1))
print(candidate if a and a.count(candidate) > len(a) // 2 else "not found")