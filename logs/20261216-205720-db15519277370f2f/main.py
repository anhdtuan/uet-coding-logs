try:
  a=list(map(int,input().split()))
  k=int(input())
  print(a.index(k))
except ValueError:
  print(-1)