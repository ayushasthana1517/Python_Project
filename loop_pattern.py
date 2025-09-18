# triangle
n=5
for i in range (1,n+1):
    for j in range(1,i+1):
        print("*",end = " ")
    print()

n=5
for i in range(1,n+1):
    print(" * " *i)

# inverted triangle
n=5
for i in range (n,0,-1):
    for j in range(1,i+1):
        print("*",end = " ")
    print()

n=5
for i in range(n,0,-1):
    print(" * " *i)

# Pyramid triangle

n=5
for i in range(1,n+1):
    print(" " * (n-i),end=" ") #used to give space where needed
    print("*"*(2*i-1)) #used to print starts for triangle

# factorial of a given number

n= 5
result = 1
while n>0:
    result = n*result
    n = n-1
print(result)

# count number of vowels in a string A E I O U

my_str = "ayush is godfather"
vowels = "aeiou"
count = 0

for char in my_str:
    if char.lower() in vowels:
        count = count+1
print(count)

# find longest word in a string 

sent = "ayush is godfather"
words = sent.split()
long_word = ""

for word in words:
    if len(word)>len(long_word):
        long_word = word
print(long_word)


# fibonacci series

# with function
def febonacci(n):
   a,b = 0,1
   count = 0
   while count <n:
       print (a)
       a,b = b, a+b
       count = count+1

febonacci(5)

# without function 
n = 5
a,b = 0,1
count = 0
while count<n:
    print(a)
    a,b=b,a+b
    count= count+1
