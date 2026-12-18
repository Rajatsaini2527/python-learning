'''What is Data Type in Python?
Data types in Python define what type of value a variable can store.
A data type tells Python whether a value is a number, text, a decimal number, or something else.

Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType
'''

# Example

x = 5
print(type(x))


'''If you want to specify the data type, you can use the following constructor functions:

Example	Data Type

x = str("Hello World")	                    str	
x = int(20)	                                int	
x = float(20.5)	                            float	
x = complex(1j)	                            complex	
x = list(("apple", "banana", "cherry"))	    list	
x = tuple(("apple", "banana", "cherry"))	tuple	
x = range(6)	                            range	
x = dict(name="John", age=36)	            dict	
x = set(("apple", "banana", "cherry"))	    set	
x = frozenset(("apple", "banana", "cherry"))	frozenset	
x = bool(5)	                                bool	
x = bytes(5)	                            bytes	
x = bytearray(5)	                        bytearray	
x = memoryview(bytes(5))	                memoryview'''


# Python Strings

'''Strings in python are surrounded by either single quotation marks, or double quotation marks.'''

print("Hello, World!")

# Multiline Strings

a = '''Hello,
World!'''

print(a)

# strings are arrays

b = "Hello, World!"
print(b[0])



# String Methods
'''Python has a set of built-in methods that you can use on strings.

Note: All string methods return new values. They do not change the original string.

Method	Description
capitalize()	Converts the first character to upper case
casefold()	Converts string into lower case
center()	Returns a centered string
count()	Returns the number of times a specified value occurs in a string
encode()	Returns an encoded version of the string
endswith()	Returns true if the string ends with the specified value
expandtabs()	Sets the tab size of the string
find()	Searches the string for a specified value and returns the position of where it was found
format()	Formats specified values in a string
format_map()	Formats specified values in a string
index()	Searches the string for a specified value and returns the position of where it was found
isalnum()	Returns True if all characters in the string are alphanumeric
isalpha()	Returns True if all characters in the string are in the alphabet
isascii()	Returns True if all characters in the string are ascii characters
isdecimal()	Returns True if all characters in the string are decimals
isdigit()	Returns True if all characters in the string are digits
isidentifier()	Returns True if the string is an identifier
islower()	Returns True if all characters in the string are lower case
isnumeric()	Returns True if all characters in the string are numeric
isprintable()	Returns True if all characters in the string are printable
isspace()	Returns True if all characters in the string are whitespaces
istitle()	Returns True if the string follows the rules of a title
isupper()	Returns True if all characters in the string are upper case
join()	Joins the elements of an iterable to the end of the string
ljust()	Returns a left justified version of the string
lower()	Converts a string into lower case
lstrip()	Returns a left trim version of the string
maketrans()	Returns a translation table to be used in translations
partition()	Returns a tuple where the string is parted into three parts
replace()	Returns a string where a specified value is replaced with a specified value
rfind()	Searches the string for a specified value and returns the last position of where it was found
rindex()	Searches the string for a specified value and returns the last position of where it was found
rjust()	Returns a right justified version of the string
rpartition()	Returns a tuple where the string is parted into three parts
rsplit()	Splits the string at the specified separator, and returns a list
rstrip()	Returns a right trim version of the string
split()	Splits the string at the specified separator, and returns a list
splitlines()	Splits the string at line breaks and returns a list
startswith()	Returns true if the string starts with the specified value
strip()	Returns a trimmed version of the string
swapcase()	Swaps cases, lower case becomes upper case and vice versa
title()	Converts the first character of each word to upper case
translate()	Returns a translated string
upper()	Converts a string into upper case
zfill()	Fills the string with a specified number of 0 values at the beginning'''