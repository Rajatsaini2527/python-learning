# Tuple

'''Tuples are used to store multiple items in a single variable.
Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.
A tuple is a collection which is ordered and unchangeable.
Tuples are written with round brackets*.
ExampleGet
Create a Tuple:'''

thistuple = ("apple", "banana", "cherry")
print(thistuple)

# Tuples can also be created without the parentheses:

tuple1 = "apple", "banana", "cherry"
print(tuple1)

# Tuple Length
'''To determine how many items a tuple has, use the len() function:
Example
Print the number of items in the tuple:'''

print(len(thistuple))


# Create Tuple With One Item
'''To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
Example
One item tuple, remember the comma:'''

tuple2 = ("apple",)
print(type(tuple2))

#NOT a tuple
tuple3 = ("apple")
print(type(tuple3))

# Create an Empty Tuple
'''To create an empty tuple, use round brackets with no content.
Example
Create an empty tuple:'''

tuple4 = ()
print(type(tuple4))

# Access Tuple Items
'''You can access tuple items by referring to the index number:
Example
Print the second item in the tuple:'''

print(thistuple[1])
print(thistuple[-1])
print(thistuple[1:3])

# Change Tuple Values
'''Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.
But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.
Example
Convert the tuple into a list to be able to change it:'''

x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)

print(x)


# Add Items

y = list(x)
y.append("orange")
x = tuple(y)
print(x)

# Loop Through a Tuple

for x in thistuple:
  print(x)

for i in range(len(thistuple)):
  print(thistuple[i])

#Join Two Tuples
tuple5 = ("a", "b", "c")
tuple6 = ("d", "e", "f")
tuple7 = tuple5 + tuple6
print(tuple7)

# Multiply Tuples

tuple8 = ("a", "b", "c")
tuple9 = tuple8 * 2
print(tuple9)


