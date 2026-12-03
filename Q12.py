text = input("Enter a string: ")
target = input("Enter the character to find: ")

first = text.find(target)
last = text.rfind(target)

if first != -1:
    print("First occurrence at index:", first)
    print("Last occurrence at index:", last)
else:
    print("Character not found")
