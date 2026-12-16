t=list(map(int, input().split()))
k=int(input())
if(len(t)>0):
    for i in range(k%len(t)):
        first = t.pop(0)
        t.append(first)
print(tuple(t))
