# Print first 10 natural numbers using while loop
count = 0
while count <=10 :
 print(count)
 count = count+1


# Exercise 2: Print the following pattern
row=5
for i in range(1,row+1):
   for j in range(1,i+1):
    print(j,end=" ")
   print("")

# Exercise 3: Calculate sum of all numbers from 1 to a given number

# n = int(input("Enter a number: "))
n = 2
total = 0
for i in range(1, n + 1):
    total += i
print("Sum from 1 to", n, "is:", total)

# Exercise 4: Print multiplication table of a given number

# num = int(input("Enter a number: "))
num = 2

print(f"\nMultiplication Table of {num}:\n")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Exercise 5: Display numbers from a list using a loop

numbers = [10, 20, 30, 40, 50]

print("Numbers in the list are:")
for i in numbers:
    print(i)

# Exercise 6: Count the total number of digits in a number - 7896532

num = 1234567
count = 0
while num != 0:
   num = num//10
   count = count+1
print(count)

# Exercise 7: Print the following pattern5 4 3 2 1 
# 4 3 2 1 
# 3 2 1 
# 2 1 
# 1

for i in range(4,-1):
   for j in range(i,-1):
      print(j,end=" ")
      print()

for i in range(0,i+1):
   for n in range(j-i,0,-1):
      print(n, end= " ")
      print()

# Exercise 8: Print list in reverse order using a loop
list = [10, 20, 30, 40, 50]
for i in list[::-1]:
   print(i, end= " ")