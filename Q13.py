text = input("Enter a string: ")
target = input("Enter the character to check: ")

if text.startswith(target) and text.endswith(target):
    print("Yes, the string starts and ends with", target)
else:
    print("No, the string does not start and end with", target)
