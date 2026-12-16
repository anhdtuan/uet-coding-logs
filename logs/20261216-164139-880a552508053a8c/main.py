a=list(map(str,input().split()))
dict={}
for i in a:
  a,b=i.split(":")
  if a not in dict:
    dict[a]=b
  else:
    dict[a][1].append(b)
print(dict)
  