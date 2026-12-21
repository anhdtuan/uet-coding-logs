try:
  n=int(input())
  a=list(map(int,input().split()))
  temp=True
  for i in range(len(a)-1,-1,-1):
    if(a[i]==7):
      print(i,end=' ')
      temp=False
  if(temp):
    print("Not found")
except ValueError:
  print("Not found")