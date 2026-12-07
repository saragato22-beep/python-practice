word = input()
shift = int(input())
encrypted = ''


for char in word:
    if char.isalpha():
        base = ord('A')
        encryption = (ord(char) - base + shift) % 26
        encrypted += chr(base + encryption)
    else:
        encrypted += char
        
print(encrypted)