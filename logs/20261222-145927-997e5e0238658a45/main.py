a = list(map(int, input().split()))
k = int(input())
print(sum(x for x in a if len(str(x)) == k))