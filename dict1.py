# Create a dictionary by extracting the keys from a given dictionary
# boy= {"name": "ayu","age":25,"gender":"M","city":"knp"}
# extract = ["name" , "city"]
# new_dict = {boy["name","city"] for key in extract}
# print(new_dict)


# Exercise 12: Delete a list of keys from a dictionary
boy= {"name": "ayu","age":25,"gender":"M","city":"knp"}
d1 = ["name","city"]
for i in d1:
    boy.pop(i)
print(boy)

# Exercise 13: Check if a value exists in a dictionary
sample_dict = {
  "name": "Kelly",
  "age":25,
  "salary": 8000,
  "city": "New york"
}
if "New york" in sample_dict.values():
    print("present")
else:
    print("not present")

# Exercise 14: Rename key of a dictionary
dict1 = {
  "name": "Kelly",
  "age":25,
  "salary": 8000,
  "city": "New york"
}

dict1['location'] = dict1.pop('city')
print(dict1)


# dict1 = {
#   "name": "Kelly",
#   "age": 25,
#   "salary": 8000,
#   "city": "New york"
# }

# # Rename key 'city' to 'location'
# dict1['location'] = dict1.pop('city')

# print(dict1)

# Exercise 15: Get the key of a minimum value
dict1 = {"one":1 , "two" :2, "three" :3}
dict1 = (min(dict1,key = dict1.get))
print(dict1)
