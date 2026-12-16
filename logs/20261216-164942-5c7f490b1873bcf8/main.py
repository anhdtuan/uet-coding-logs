a=list(map(int,input().split()))
dict={"positives":0,"negatives":0,"zeros":0}
for i in a:
  if i==0:
    dict["zeros"]+=1
  elif i<0:
    dict["negatives"]+=1
  else:
    dict["positives"]+=1
print(dict)