def count_occurrences(arr: list, x: int) -> int :
  count=0
  for i in arr:
    if(i==x):
      count+=1
  return count
a=list(map(int,input().split()))
x=int(input())
print(count_occurrences(a,x))