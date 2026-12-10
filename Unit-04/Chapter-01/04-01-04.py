times = int(input())
list_1 = []

for i in range(times):
    list_1.insert(0, 1)
    
print(list_1[0:100])
print(f'list length: {len(list_1)}')