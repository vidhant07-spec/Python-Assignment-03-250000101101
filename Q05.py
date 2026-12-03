text = input("Enter a string: ")
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text
if reversed_text == text:
    print("Yes it is a palindrome string")
else:
    print(("No it is not a palindrome string"))
