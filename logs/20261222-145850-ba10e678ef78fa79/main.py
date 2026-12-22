import ast
nums = ast.literal_eval(input())
print([sum(x < nums[i] for x in nums[i+1:]) for i in range(len(nums))])