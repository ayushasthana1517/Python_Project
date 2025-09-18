
# Exercise 8: Print list in reverse order using a loop
list = [10, 20, 30, 40, 50]
for i in list[::-1]:
   print(i)

# Exercise 9: Display numbers from -10 to -1 using for loop

for i in range(-10,0):
   print(i)

# Find the factorial of a given number
num=5
fact=1
for i in range(1,num+1):
   fact=fact*i
   print(fact)

# Reverse a integer number

num = 12345
reversed_num = 0

while num > 0:
    digit = num % 10         # Get the last digit
    reversed_num = reversed_num * 10 + digit
    num //= 10               # Remove the last digit

print(reversed_num) 

# check if number is palindrome or not 
num = 12321
rev_num=0

while num!=0:
   digit = num%10
   rev_num=rev_num*10+digit
   num//= 10

if rev_num == num:
   print(num,"is palindrome")
else:
   print(num, "is not palindrome")


num = 153
