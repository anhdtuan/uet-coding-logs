def prime(x):
  if(x<2):
    return False
  for i in range(2,int(x**0.5)+1,1):
    if(x%i==0):
      return False
  return True
n=int(input())
ans=0
for i in range(1,int(n**0.5)+1,1):
  if(n%i==0):
    if(prime(n//i)):
      ans=max(ans,n//i)
    if(prime(i)):
      ans=max(ans,i)
print(ans)
