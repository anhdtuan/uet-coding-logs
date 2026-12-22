s = input().strip()
t = None
while s != t: t = s; s = s.replace("()", "").replace("[]", "").replace("{}", "")
print(("YES", "NO")[bool(s)])