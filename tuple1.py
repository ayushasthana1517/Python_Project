# Removing Duplicates from Tuple
my_tuple = (1,3,5,5,7,8,7,"ball","ball","ring",4,6)
dup = set((my_tuple))
print(dup)

# Filter Tuples
my_tuple = (1,3,5,5,7,8,7,"ball","ball","ring",4,6)
filtered = tuple(filter(lambda x : x!="ball", my_tuple))
print(filtered)

# Map Tuples
my_tuple = (1, 2, 2, 3, 1, 4, 5, 4)
squared_num = tuple(map(lambda x: x*x ,my_tuple))
print(squared_num)

# Sort a tuple of tuples by 2nd item
num = ((1, 2), (3, 4, 1, 0, 2), (5, 6))
sorted_tuple = tuple(sorted(num[1]))
print(sorted_tuple)

# Count Elements
my_tuple = (1, 2, 2, 3, 1, 4, 5, 4)
t = len(my_tuple)
count = (my_tuple.count(2))
print(t)
print(count)

tuple1 = (11, [22, 33], 44, 55)
m_tuple = (tuple1[0],tuple(tuple1[1]),tuple1[2],tuple1[3])
print(m_tuple)

tuple1 = (11, [22, 33], 44, 55)
tuple1[1] = 20
tuple1[2] = 30
print(tuple1)





