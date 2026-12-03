text = input("Enter a string: ")
upper_count = 0
lower_count = 0

for char in text:
    if "A" <= char <= "Z":
        upper_count += 1
    elif "a" <= char <= "z":
        lower_count += 1

print("Uppercase:", upper_count)
print("Lowercase:", lower_count)
