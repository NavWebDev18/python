#Maximum Subarray Sum even if array contains negative values- Kadane's Algorithm
nums = [-2,1,-3,4,-1,2,1,-5,4]

curr_sum = 0
max_sum = float("-inf")
for i in range(len(nums)): 
    curr_sum += nums[i]
    max_sum = max(max_sum,curr_sum)
    if curr_sum < 0:
        curr_sum = 0 
    
print(max_sum)