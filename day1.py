# PYTHON BASICS - WEEK 1
# 21. Print name, age, and city on separate lines
print("Nikitha")
print(20)
print("Hyderabad")


# 22. Print three values separated by hyphens
print("Python", "Java", "C", sep="-")


# 23. Print Loading... and done on the same line
print("Loading...", end="")
print("done")


# 24. Print a date using sep
print("2024", "01", "15", sep="/")


# 25. Print a two-line address using \n
print("Hyderabad\nTelangana")


# 26. Print name and score using tab space
print("Name\tScore")
print("Nikitha\t95")
print("Ravi\t85")


# 27. Print a Windows file path with backslashes
print("C:\\Users\\Nikitha\\Desktop")


# 28. Print a sentence containing double quotes
print('She said "Hello"')


# 29. Build a sentence using an f-string
name = "Nikitha"
age = 20
print(f"{name} is {age}")


# 30. Build a sentence using comma-separated print
name = "Nikitha"
age = 20
print(name, "is", age)


# 31. Build a sentence using + and str()
name = "Nikitha"
age = 20
print(name + " is " + str(age))


# 32. Explain why 'Age: ' + 25 fails and fix it three ways

# Method 1: Using str()
print("Age: " + str(25))

# Method 2: Using comma
print("Age:", 25)

# Method 3: Using f-string
print(f"Age: {25}")


# 33. Print pi rounded to 2 decimal places
pi = 3.141592
print(f"{pi:.2f}")


# 34. Print a number with thousands separators
n = 1250000
print(f"{n:,}")


# 35. Print a decimal as a percentage with one decimal
x = 0.256
print(f"{x:.1%}")


# 36. Print an empty line between two messages
print("Hello")
print()
print("Welcome")


# 37. Predict output using sep and end
print('a', 'b', sep='', end='!')
print('c')


# 38. Print a 3x3 box of stars using \n
print("* * *\n* * *\n* * *")

# 39. Add an inline comment
age = 20  # Stores the person's age
print(age)

# 41. Write a multi-line string using triple quotes
"""
This is a multi-line
string written using
triple quotes.
"""

# 42. Comment out a line of code
print("Welcome")


# 43. Write a function with a one-line docstring
def greet():
    """This function displays a greeting."""
    print("Hello")

greet()

# 44. Print a function's docstring using __doc__
def greet():
    """This function displays a greeting."""

print(greet.__doc__)


# 46. Rewrite a WHAT comment into a WHY comment
age = 20
age = age + 1
print(age)


# 47. Use comments to outline a program before coding
a = 10
b = 20
result = a + b
print(result)


# 48. Why Python has no dedicated multi-line comment.
print("1", "2", "3", sep="-", end="!\n")
print("next")
