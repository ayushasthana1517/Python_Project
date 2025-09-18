# filter list for empty strings.
list1 = ["Mike", "", "Emma", "Kelly", "", "Brad"]
l1 = list(filter (None,list1))
print(l1)

# Exercise 12: Remove Duplicates from list
duplicates = [1, 2, 2, 3, 1, 4, 5, 4]
D = list(set(duplicates))
print(D)

# Exercise 13: Remove all occurrences of a specific item from a list
list1 = [5, 20, 15, 20, 25, 50, 20]
L = list(filter(lambda x: x != 20, list1))
print(L)

# Exercise 14: List Comprehension for Numbers

my_list = [1, 2, 3, 'Jessa', 4, 5, 'Kelly', 'Jhon', 6]
# for items in my_list:
#     if type(items) == str:
#         my_list.remove(items)
#         print(my_list)

num = [i for i in my_list if isinstance(i,(int))]
print(num)

# Exercise 16: Flatten Nested List
list_of_lists = [[1, 2], [3, 4], [5, 6, 7]]
list1 = [ items for sublist in list_of_lists for items in sublist]
print(list1)

# Exercise 18: Concatenate two lists in the following order
list1 = ["M", "na", "i", "Ke"]
list2 = ["y", "me", "s", "lly"]

list3=[i+j for i,j in zip(list1,list2)]
print(list3)

# Exercise 19: Iterate both lists simultaneously
list1 = ["Hello ", "take "]
list2 = ["Dear", "Sir"]


list3 = [i+j for i in list1 for j in list2]
print(list3)

# Exercise 21: Add new item to list after a specified item
list1 = [2,4,6,8,10]
list1.insert(2,6)
print(list1)

# Exercise 19: Iterate both lists simultaneously

# list1 = [10, 20, 30, 40]
# list2 = [100, 200, 300, 400]
# for x,y in (list1,list2):
#     print(x,y[::1])

# Exercise 22: Extend nested list by adding the sublist
list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
sub_list = ["h", "i", "j"]
list1[2][1][2].extend(sub_list)
print(list1)

# Exercise 23: Replace list’s item with new value if found

list1 = [1, 2, 2, 3, 1, 4, 5, 4]
list1[2] = 3
print(list1)


