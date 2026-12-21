a=input().split()
for i in range(len(a)):
  for j in range(i+1,len(a)):
    if len(a[i])>len(a[j]) or (len(a[i])==len(a[j]) and a[i]>a[j]):
      a[i],a[j]=a[j],a[i]
print(*a)