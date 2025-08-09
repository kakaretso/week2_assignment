# Step 1: Create an empty list
my_list = []
my_list.extend([10, 20, 30, 40])

# Step 3: Insert 15 at the second position (index 1)
my_list.insert(1, 15)

# Step 4: Extend with [50, 60, 70]
my_list.extend([50, 60, 70])

# Step 5: Remove the last element
my_list.pop()

# Step 6: Sort in ascending order
my_list.sort()

# Step 7: Find and print index of value 30
index_30 = my_list.index(30)
print("Index of 30:", index_30)

# Final output of the list
print("Final List:", my_list)
