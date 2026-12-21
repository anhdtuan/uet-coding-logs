try:
  a=list(map(int,input().split()))
  k=int(input())
  print(a.index(k)+1)
except ValueError:
  print(-1)