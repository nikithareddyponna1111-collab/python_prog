
# 59. Create variables for name, age, height, and student status
name = "Nikitha"
age = 20
height = 5.4
is_student = True

print(name)
print(age)
print(height)
print(is_student)


# 60. Explain why = is assignment, not equality
x = 10
print(x)  # Assigns 10 to x


# 61. Predict output: x=5; y=x; x=10; print(x,y)
x = 5
y = x
x = 10
print(x, y)  # Output: 10 5


# 62. Show a variable changing type from int to str to list
value = 10
print(value, type(value))

value = "Python"
print(value, type(value))

value = [10, 20, 30]
print(value, type(value))


# 63. Five hard rules for naming a variable
# 1. Must start with a letter or underscore.
# 2. Cannot start with a digit.
# 3. Can contain letters, digits, and underscores.
# 4. Cannot contain spaces.
# 5. Cannot use Python keywords.


# 64. Classify 8 names as valid or invalid
# Valid names
name = "Python"
age2 = 20
_student = True
total_marks = 90

# Invalid names (shown as comments)
# 2score = 50       # Starts with a digit
# my name = "Ram"   # Contains a space
# class = 10        # Python keyword
# total-marks = 90  # Contains a hyphen


# 65. Why does 2score = 1 fail but score2 = 1 work?
score2 = 1
print(score2)  # Output: 1
# 2score is invalid because a variable cannot start with a digit.


# 66. Why does class = 5 fail?
# class is a reserved Python keyword.
class_name = 5
print(class_name)  # Output: 5


# 67. Rewrite badly named variables into descriptive snake_case
count = 10
student_name = "Ram"
total_marks = 95
phone_number = 9876543210

print(count, student_name, total_marks, phone_number)


# 68. Name a constant for maximum login attempts
MAX_ATTEMPTS = 3
print(MAX_ATTEMPTS)


# 69. Four Python keywords you cannot use as names
# if, for, class, while
# Example:
# if = 10  # Invalid


# 70. Show age, Age, and AGE are three different variables
age = 20
Age = 21
AGE = 22

print(age)
print(Age)
print(AGE)


# 71. Four Python naming conventions
# snake_case
student_name = "Ram"

# UPPER_CASE
MAX_ATTEMPTS = 3

# PascalCase
StudentDetails = "Python"

# Leading underscore
_internal = 100

print(student_name, MAX_ATTEMPTS, StudentDetails, _internal)


# 72. Create a valid variable name using an underscore prefix
_internal = "Private variable"
print(_internal)
