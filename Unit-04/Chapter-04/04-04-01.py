num_ingredients = int(input())
list = []

for i in range(num_ingredients):
    amount_ingredient = int(input())
    list.append(amount_ingredient * 2)
    
print(list)
