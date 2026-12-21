def binsearch(arr,target):
  l=0
  r=len(arr)
  while(l<=r):
    mid=(l+r)//2
    if(arr[mid]<= target):
      l=mid
    else:
      r=mid
