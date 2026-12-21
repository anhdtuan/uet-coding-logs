dict={}
b=0
a=list(map(int,input().split()))
for i in range(len(a)):
  if(a[i] not in dict):
    dict[a[i]]=1
  else:
    dict[a[i]]+=1
for key,value in dict.items():
  b=max(b,value)
for key,value in dict.items():
  if(value==b):
    print(f"{key} xuat hien nhieu nhat, som nhat, {b} lan")
    break