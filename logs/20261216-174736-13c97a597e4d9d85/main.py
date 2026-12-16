try:
  a=list(map(int,input().split()))
  b=list(map(int,input().split()))
  d=[]
  for i in a:
    if i in b:
      d.append(i)
  print(d)
except ValueError:
  print('[]')