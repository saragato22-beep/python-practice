list= []

for i in range(5):
    thing = input()
    list.append(thing)
    
slice_start = int(input())
slice_stop = int(input())

print(list)
print(list[slice_start:slice_stop])
