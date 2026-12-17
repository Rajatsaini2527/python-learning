'''Variables
Variables are containers for storing data values and in python Variable names are case-sensitive.'''

x = 5
X = 10
y = "John"
print(x)
print(y)
print(X)


'''Get the Type
You can get the data type of a variable with the type() function.

Example'''

print(type(x))
print(type(y))


'''Many Values to Multiple Variables
Python allows you to assign values to multiple variables in one line:

Example'''

x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

'''Global Variables

Global variables can be used by everyone, both inside of functions and outside.

Example
Create a variable outside of a function, and use it inside the function'''

x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc()


'''The global Keyword
when you create a variable inside a function, that variable is local, and can only be used inside that function.

To create a global variable inside a function, you can use the global keyword.

Example
If you use the global keyword, the variable belongs to the global scope:'''

def myfunc2():
  global x
  x = "fantastic"

myfunc2()

print("Python is " + x)

