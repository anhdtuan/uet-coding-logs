d1=eval(input())
d2=eval(input())
for k,v in d1.items():
  if k in d2:
    d2[k]+=v
  else:
    d2[k]=v
ans=dict(sorted(d2.items()))
print(ans)