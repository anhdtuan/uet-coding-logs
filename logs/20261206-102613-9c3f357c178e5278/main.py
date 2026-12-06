a=list(map(int,input().split()))
k=int(input())
print(a.index(k)+1 if k in a else -1)        