# Exercise 1: Create a function in Python

def greet(name):
    return"Hello," +name
print(greet("Ayu"))

def cube(x):
    return x*x*x
print(cube(3))

# Exercise 2: Create a function with variable length of arguments

def arguments(x,y):
    return x+y,x*y,x%2,y*2
print(arguments(20,2))

def arguments(x,y):
    return x,y
print(arguments(20,2))

# Exercise 3: Return multiple values from a function
# Exercise 4: Create a function with a default argument-left
def default_arg(name="ayu",x=10):
    # return x
    print(default_arg())

# Exercise 5: Create an inner function- left

def func1(greet):
    def func2():
        return "welcome"
    return(message,name)
print(greet,"Ayu")
