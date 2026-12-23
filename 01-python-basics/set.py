# Python Sets

'''Sets are used to store multiple items in a single variable.
Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, 
all with different qualities and usage.
A set is a collection which is unordered, unchangeable*, and unindexed.'''

# Example

from collections.abc import Set

from matplotlib import use


thisset = {"apple", "banana", "cherry"}
print(thisset)


# Set Items
'''Set items are unordered, unchangeable, and do not allow duplicate values.'''

# Unordered
'''Unordered means that the items in a set do not have a defined order.
    Set items can appear in a different order every time you use them, and cannot be referred to by index or key.'''

# Unchangeable
'''Set items are unchangeable, meaning that we cannot change the items after the set has been created.'''

# Duplicates Not Allowed

DuplicatesSet = {"apple", "banana", "cherry", "apple"}
print(DuplicatesSet) 

'''Example
A set with strings, integers and boolean values:'''

set1 = {"abc", 34, True, 40, "male"}
print(set1)

# Add Items
thisset.add("orange")
print(thisset)

# To add items from another set into the current set, use the update() method.

tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)