text = input("Enter a string: ")
digits = 0
alphabets = 0
special = 0

for char in text:
    if ("a" <= char <= "z") or ("A" <= char <= "Z"):
        alphabets += 1
    elif "0" <= char <= "9":
        digits += 1
    else:
        special += 1

print("Alphabets:", alphabets)
print("Digits:", digits)
print("Special characters:", special)
