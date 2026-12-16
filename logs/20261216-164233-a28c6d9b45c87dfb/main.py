a=list(map(str,input().split()))
dict={}
for i in a:
  a,b=i.split(":")
  if a not in dict:
    dict[a]=list(b)
  else:
    dict[a].append(b)
print(dict)
  