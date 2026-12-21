def binary_search(arr, left, right, target):
    while left<=right:
        mid=left+(right-left)//2
        if arr[mid]==target:
            return mid+1
        elif arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return -1
a=list(map(int,input().split()))
k=int(input())
print(binary_search(a,0,len(a)-1,k))