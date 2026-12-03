t = (10, 20, 30)

print("Original tuple:", t)

try:
    t[0] = 50
except TypeError:
    print("Tuple is immutable")

new_tuple = t + (40, 50)

print("Modified tuple:", new_tuple)
