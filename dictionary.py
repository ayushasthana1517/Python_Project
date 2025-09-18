boy= {"name": "ayu","age":25,"gender":"M","city":"knp"}
print(boy["city"])

boy["age"]=20
print(boy)

# delete
del boy["city"] 
print(boy)

# Exercise 3: Dictionary from Lists

keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]
var= dict(zip(keys,values))
print(var)

# Exercise 4: Clear Dictionary
abs= {"name": "ayu","age":25,"gender":"M","city":"knp"}
abs.clear()
print(abs)

# Exercise 5: Merge two Python dictionaries into one
dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
var = {**dict1,**dict2}
print(var)

# print(dict1.update(dict2))