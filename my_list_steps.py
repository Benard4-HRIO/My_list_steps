my_list = []
print("Step 1:", my_list)
# append 10,20,30,40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("Step 2:", my_list)

# insert 15 at second position
my_list.insert(1, 15)
print("Step 3:", my_list)

# extend with [50,60,70]
my_list.extend([50, 60, 70])
print("Step 4:", my_list)

# remove last element
removed = my_list.pop()
print("Step 5:", my_list, "| removed:", removed)

# sort
my_list.sort()
print("Step 6 (sorted):", my_list)

# index of 30
index_30 = my_list.index(30)
print("Step 7: index of 30 is", index_30)