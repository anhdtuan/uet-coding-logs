def hopso(x):
  if(x<2):
    return False
  for i in range(2,int(x**0.5)+1,1):
    if(x%i==0):
      return True
  return False
n=int(input())
for i in range(1,n):
  for j in range(i+1,n):
    if(hopso(i) and hopso(j) and x+y==n):
      print("YES")
      break
