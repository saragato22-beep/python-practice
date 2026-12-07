M = input()
shift_1 = int(input())
shift_2 = int(input())
shift_3 = int(input())
encrypted = ''
key_counter = 0

for char in M:
    if char.isalpha():
        if key_counter % 3 == 0:
            shift = shift_1
        elif key_counter % 3 == 1:
            shift = shift_2
        else:
            shift = shift_3

        if char.isupper():
            base = ord('A')
        else:
            base = ord('a')

        new_char = (ord(char) - base + shift) % 26
        encrypted += chr(base + new_char)
        key_counter += 1
    else:
        encrypted += char

print(encrypted)
