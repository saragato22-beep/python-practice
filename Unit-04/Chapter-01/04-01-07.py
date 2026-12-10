num_ints = int(input())
nums = []

for i in range(num_ints):
    num = int(input())
    nums.append(num)
    
nums.sort()
print(nums)