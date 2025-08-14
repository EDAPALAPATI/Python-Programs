'''#1. len(Dict) - Returns the length of dictionary.  That is number of items (key-value pairs).
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
number_of_items = len(dict)
print(f"The number of items in the dictionary is: {number_of_items}")
'''

'''#2. str(Dict) - Returns a string representation of the dictionary.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
string_representation = str(dict)
print("The string representation of the dictionary is:",string_representation)
'''

'''#3 . Dict.clear() - Deletes all entries in the dictionary.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
print("Before clearing:",dict)
dict.clear()
print("After clearing:",dict)
'''

'''#4. Dict.copy() - Returns a shallow copy of the dictionary, i.e; the dictionary returned will not have a duplicate copy of 'Dict' but will have the same reference.
original_dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
copy_dict = original_dict.copy()
print("\nOriginal dictionary:")
print(original_dict)
print("\nCopied dictionary:")
print(copy_dict)
'''

'''#5. Dict.fromkeys(seq[,val]) - Creates a new dictionary with keys from 'seq' and values set to 'val'.  If no 'val' is specified then, none is assigned as default value.
keys = ["apple", "banana", "orange", "mango"]
value = 0
new_dict = dict.fromkeys(keys, value)
print("\nDictionary created using fromkeys() with default value 0:",new_dict)
new_dict_with_none = dict.fromkeys(keys)
print("\nDictionary created using fromkeys() with default value None:",new_dict_with_none)
'''

'''#6. Dict.get(key) - Returns the value for the key passed as argument.  If the key is not present in dictionary, it will return the default value.  If no default value is specified the it will return None.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
apple_value = dict.get("apple")
banana_value = dict.get("banana")
grape_value = dict.get("grape", "Not Found")  # Default value if the key is not present
print(f"The value for 'apple' is: {apple_value}")
print(f"The value for 'banana' is: {banana_value}")
print(f"The value for 'grape' is: {grape_value}")  # 'grape' key does not exist, should return "Not Found"
# here f used in print statement is formatted string literals
'''

'''#7. Dict.has_key(key) - Returns 'True' if the key is present in the dictionary and 'False' otherwise.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
key_to_check = "banana"
key_exists = key_to_check in dict# using in operator
print(f"Does the key '{key_to_check}' exist in the dictionary? {key_exists}")
key_to_check = "grape"
key_exists = key_to_check in dict #using 'in' operator
print(f"Does the key '{key_to_check}' exist in the dictionary? {key_exists}")
'''

'''#8. Dict.items() - Returns a list of tuples (key-value pair).
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
items_view = dict.items()
items_list = list(items_view)
print("\nList of (key, value) pairs:")
print(items_list)
print("\nIterating over dictionary items:")
for key, value in dict.items():
    print(f"Key: {key}, Value: {value}")
'''

'''#9. Dict.keys() - Returns a list of keys in the dictionary.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
keys_view = dict.keys()
keys_list = list(keys_view)
print("\nList of keys in the dictionary:",keys_list)
print("\nIterating over dictionary keys:")
for key in dict.keys():
    print(f"Key: {key}")
'''

'''#10. Dict.setdefault(key,value) - Sets a default value for a key that is not present in the dictionary.
dict = {
    "apple": 3,
    "banana": 5
}
orange_value = dict.setdefault("orange", 2)
banana_value = dict.setdefault("banana", 10)
print("Updated dictionary:",dict)
print("\nThe value for 'orange' is:", orange_value)
print("The value for 'banana' is:", banana_value)
'''

'''#11. Dict1.update(Dict2) - Adds the key-value pairs of 'Dict2' to the key-value pairs of 'Dict1'.
dict1 = {
    "apple": 3,
    "banana": 5
}

dict2 = {
    "banana": 10,  # This will update the value of 'banana' in dict1
    "orange": 2,   # This will be added to dict1
    "mango": 4     # This will be added to dict1
}
dict1.update(dict2)
print("\nUpdated dictionary:",dict1)
'''

'''#12. Dict.values() - Returns a list of values in a dictionary.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
values_view = dict.values()
values_list = list(values_view)
print("\nList of values in the dictionary:")
print(values_list)
print("\nIterating over dictionary values:")
for value in dict.values():
    print(f"Value: {value}")
    '''

'''#13.Dict.iteritems() - Used to iterate through items in a dictionary.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
print("\nIterating over dictionary items:")
for key, value in dict.items():
    print(f"Key: {key}, Value: {value}")
'''

'''#14.  in and not in - Checks whether a given key is present in dictionary or not.
dict = {
    "apple": 3,
    "banana": 5,
    "orange": 2,
    "mango": 4
}
key_to_check = "banana"
if_present = key_to_check in dict
print(f"\nIs the key '{key_to_check}' present in the dictionary? '{if_present}'")
key_to_check = "grape"
if_present = key_to_check in dict
print(f"\nIs the key '{key_to_check}' present in the dictionary? '{if_present}'")
'''