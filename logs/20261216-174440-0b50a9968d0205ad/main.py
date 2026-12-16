a=tuple(map(int,input().split()))
c=()
l=()
for i in a:
  if(i%2==0):
    c+=(i,)
  else:
    l+=(i,)
print(c,l,sep='\n')