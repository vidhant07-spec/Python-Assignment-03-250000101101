a = [1, 2, 3]
b = a
b.append(4)
print("Direct assignment:", a, b)

c = [1, 2, 3]
d = c.copy()
d.append(4)
print("Using copy():", c, d)
