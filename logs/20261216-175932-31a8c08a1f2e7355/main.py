nums=list(map(int,input().split()))
tang=giam=True
for i in range(len(nums)-1):
 if nums[i]>=nums[i+1]:
   tang=False
 if nums[i]<=nums[i+1]:
   giam=False
 if not tang and not giam:
   break
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
