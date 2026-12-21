a=eval(input())
chan=[]
le=[]
for i in range(len(a)):
  if(a[i]%2==0):
    chan.append(a[i])
  else:
    le.append(a[i])
chan.sort()
le.sort(reverse= True)
print(le+chan)