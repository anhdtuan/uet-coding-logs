a=list(map(str,input().split()))
dict={}
for i in a:
  a,b=i.split(":")
  if a not in dict:
    a[dict]=b
  else:
    a[dict].append(b)
print(dict)
  