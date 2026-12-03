numbers = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
print("Index 2 to 5:", numbers[2:6])       

print("From start to index 3:", numbers[:4])
print("From index 6 to end:", numbers[6:])   
print("Full shallow copy:", numbers[:])     

print("Last 3 elements:", numbers[-3:])     
print("All except last 3:", numbers[:-3])   
print("From -5 to -2:", numbers[-5:-1])      

print("Every 2nd element:", numbers[::2])   
print("Index 1 to 7, step 2:", numbers[1:8:2]) 

print("Reversed list:", numbers[::-1])     
print("Reverse from index 7 to 2:", numbers[7:1:-2]) 
