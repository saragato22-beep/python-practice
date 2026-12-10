day = int(input())

days_of_week = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

if 8 > day > 0:
    print(days_of_week[day-1])
else:
    print('Invalid day of the week')