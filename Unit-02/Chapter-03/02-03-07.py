ang1 = int(input())
ang2 = int(input())
ang3 = int(input())

sum = ang1 + ang2 + ang3

if ang1 > 0 and ang2 > 0 and ang3 > 0 and sum == 180:
    print('valid triangle')
else:
    print('not a valid triangle')