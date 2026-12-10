num_ints = int(input())
nums = []

for i in range(num_ints):
    num = int(input())
    nums.append(num)
    
sorted = sorted(nums)
print(f'unsorted list: {nums} \n sorted list: {sorted}')
