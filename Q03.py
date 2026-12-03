text = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = 0
conso = 0
for char in text:
    if char in vowels:
        count += 1
    else:
        conso += 1
print(count,conso)
