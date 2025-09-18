#Exercise 1: Perform Basic List Operations
# 1- Access any item 
# 3- initialization of list
l1 = [2,"hello",4,"world"]
print(l1)
print(l1[2])
print(l1[1][4])
# 2- print length of list
print(len(l1))
#Exercise 2: Perform List Manipulation

# Change Element: Change the second element of a list to 200 and print the updated list.
# Append Element: Add 600 o the end of a list and print the new list.
# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
# Remove Element (by value): Remove 600 from the list and print the list.
# Remove Element (by index): Remove the element at index 0 from the list print the list.
l1[1]=200
print(l1)

l1.append(3000)
print(l1)

l1.remove(2)
print(l1)

del l1[2]
print(l1)

# Exercise 3: Sum and average of all numbers in a list
sum_list= sum(l1)
print(sum_list)

average = sum_list/len(l1)
print(average)

# Exercise 4: Reverse a list
L2 = [2,3,4,5,6]
print(L2[::-1])
# L2.reverse()
# print(L2)

# Exercise 5: Turn every item of a list into its square
numbers = [1, 2, 3, 4, 5, 6, 7]
num = [ ]
for i in numbers:
    num.append(i*i)
print( num )

# Exercise 6: Find Maximum and Minimum
numbers = [5,8.5,2.3,9.1,4]
print(max(numbers))
print(min(numbers))

# Exercise 7: Count Occurrences
numbers = [5,8,8,2,9,9,4,5,8,2]
print(numbers.count(8))
print(numbers.count(9))

# Exercise 8: Sort a list of numbers
numbers = [5,8,8,2,9,9,4,5,8,2]
numbers.sort()
print(numbers)

# Exercise 9: Create a copy of a list
numbers = [1, 2, 3, 4, 5, 6, 7]
num = numbers
print(num)

# Exercise 10: Combine two lists
numbers = [1, 2, 3, 4, 5, 6, 7]
num = [5,8,8,2,9,9,4,5,8,2]
print(numbers+num)

# Exercise 11: Remove empty strings from the list of strings
ball_colour = ["blue","red","green","","yellow",""]
num = list(filter(None,ball_colour))
print(num)

# Exercise 12: Remove Duplicates from list
num = [5,8,8,2,9,9,4,5,8,2]
new_list=list(set(num))
print(new_list)

# Exercise 13: Remove all occurrences of a specific item from a list
numbers = [1, 2, 3,3,1,4, 2,3, 4, 2, 5]
remove_item = 3
numbers= [i for i in numbers if i != remove_item]
print(numbers)

list1 = [5, 20, 15, 20, 25, 50, 20]

while 20 in list1:
    list1.remove(20)
print(list1)
# [x for x in my_list if x != item_to_remove]

# Exercise 14: List Comprehension for Numbers

# Exercise 15: Access Nested Lists
# Given a nested list, print the element '55'.

nested_list = [[10, 20, 30], [44, 55, 66], [77, 87, 99]]
print(nested_list[1][1])

list1 = [5, 20, 15, 20, 25, 50, 20]
s = sum(list1)
L = len(list1)
avg = s/L
print(avg)

my_list = ['a', 'c', 'd']
my_list.insert(1,'b')  # Insert 'b' at index 1
print(my_list)  # Output: ['a', 'b', 'c', 'd']

nested_list = [[10, 20, 30], [44, 55, 66], [77, 87, 99]]
print(nested_list[1][1])