# List
'''Lists are used to store multiple items in a single variable.
Lists are one of 4 built-in data types in Python used to store collections of data,
the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.
Lists are created using square brackets:'''

# Example

thislist = ["apple", "banana", "cherry"]
print(thislist)

# List Length
'''To determine how many items a list has, use the len() function:'''

arr = ["apple", "banana", "cherry"]
print(len(arr))

# Access Items

print(arr[1])

# Negative Indexing

print(arr[-1])

# Range of Indexes

secondlist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]

print(secondlist[2:5])
print(secondlist[:4])
print(secondlist[2:])

# Range of Negative Indexes
print(secondlist[-4:-1])
print(secondlist[-4:])
print(secondlist[:-2])

# Check if Item Exists
if "apple" in secondlist:
  print("Yes, 'apple' is in the fruits list")
else:
  print("No, 'apple' is not in the fruits list")

# Change Item Value

secondlist[1] = "blackcurrant"
print(secondlist)

# Add List Items

secondlist.append("date")
print(secondlist)

secondlist.insert(1, "banana2")
print(secondlist)

secondlist.extend(["orange2", "kiwi2"])
print(secondlist)

# Remove List Items

secondlist.remove("banana2")
print(secondlist)

secondlist.pop(1)
print(secondlist)

secondlist.pop()
print(secondlist)

secondlist.clear()
print(secondlist)

# Sort Lists

numberlist = [100, 50, 65, 82, 23]

numberlist.sort()
print(numberlist)

numberlist.sort(reverse=True)
print(numberlist)

# Join Two Lists

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)


for x in list2:
  list1.append(x)

print(list1)

# List Methods
'''Method	Description
append()	Adds an element at the end of the list
clear()	    Removes all the elements from the list
copy()	    Returns a copy of the list
count()	    Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	    Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	    Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	    Sorts the list'''