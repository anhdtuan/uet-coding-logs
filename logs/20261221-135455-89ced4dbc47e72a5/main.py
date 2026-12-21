def hopso(x):
  if(x<2):
    return False
  for i in range(2,int(x**0.5)+1,1):
    if(x%i==0):
      return True
  return False
count=0
n=int(input())
for i in range(1,int(n**0.5)+1,1):
  if(n%i==0):
    if(hopso(i)):
      count+=1
    if(hopso(n//i)):
      count+=1
print(count-1)