a=list(map(int,input().split()))
p=[0]*(len(a))
p[0]=a[0]
for i in range(1,len(a)):
  p[i]=a[i]+p[i-1]
print(p)