n=int(input())
a=['']*(n)
for i in range(n):
  a[i]=input()
id=a.index('Nemo')
if(id==0):
  print(f"{a[-1]} and {a[1]}")
elif(id==n-1):
  print(f"{a[n-2]}and {a[0]}")
else:
  print(f"{a[id-1]} and {a[id+1]}")