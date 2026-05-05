# 1) Create a list and print it
L = [10, 20, 30, 40, 50]
print("Original List:", L)

# 2) Initialize count
count = 0

# 3) Loop through the list to calculate sum
for i in L:
    count += i

# 4) Calculate average
avg = count / len(L)

# 5) Print sum and average
print("Total Sum:", count)
print("Average:", avg)

# 6) Sort the list
L.sort()

# 7) Print smallest and largest elements
print("Smallest element:", L[0])
print("Largest element:", L[-1])