numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)
item = int(input("Enter the element to remove: "))
if item in numbers:
    numbers.remove(item)
    print("Updated list:", numbers)
else:
    print("Element not found in the list.")
