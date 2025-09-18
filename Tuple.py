# Exercise 1: Perform Basic Tuple Operations

my_tuple = (1,3,5,7,"ball","ring",4,6)
print(my_tuple[2])
print(len(my_tuple))

# Exercise 2: Tuple Repetition

t2 = (2,3,5,"pen")
var = t2*3
print(var)

# Exercise 3: Slicing Tuples

t2 = (1,3,5,8)
print(t2[2:4])

# Exercise 4: Reverse the tuple

t2 = (1,3,5,7)
print(t2[::-1])

# Exercise 5: Access Nested Tuples
tuple1 = ("Orange", [10, 20, 30], (5, 15, 25))
print(tuple1[1][1])

# Exercise 7: Unpack the tuple into 4 variables
tuple1 = (10, 20, 30, 40)
a,b,c,d=tuple1
print(a)
print(b)
print(c)
print(d)

# Exercise 8: Swap two tuples in Python
t1 = (11, 22)
t2 = (99, 88)
t1,t2=t2,t1
print(t1)
print(t2)

# Exercise 9: Copy Specific Elements From Tuple
tuple1 = (11, 22, 33, 44, 55, 66)
tuple2= print(tuple1[3:5])

# Exercise 10: List to Tuple
my_list = [10, 20, 30]
my_tuple = print(tuple(my_list))
