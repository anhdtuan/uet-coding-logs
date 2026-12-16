def p(a,b):
  if(a<=b):
    return (a,b)
  else:
    return (b,a)
a=list(map(int,input().split()))
k=int(input())
d=[]
for i in range(len(a)):
  for j in range(i+1,len(a)):
    if(a[i]+a[j]==k):
      d.append(p(a[i],a[j]))
d=set(d.sort())
print(d)