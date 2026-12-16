
# CONSISTENCY AI - WEEK 2


# 27. Get the first and last character of 'Consistency'
s = "Consistency"
print(s[0])   # C
print(s[-1])  # y


# 28. Get the 5th character of 'Programming'
s = "Programming"
print(s[4])  # r


# 29. Slice the first 4 characters of 'Consistency'
s = "Consistency"
print(s[:4])  # Cons


# 30. Slice the last 3 characters of 'Consistency'
s = "Consistency"
print(s[-3:])  # icy


# 31. Slice everything except the last 2 characters
s = "Consistency"
print(s[:-2])  # Consistenc


# 32. Slice characters from index 2 to 7
s = "Consistency"
print(s[2:8])  # nsistec


# 33. Get every 2nd character of 'Consistency'
s = "Consistency"
print(s[::2])  # Cnscny


# 34. Reverse the string 'Python' using slicing
s = "Python"
print(s[::-1])  # nohtyP


# 35. Check if 'Consistency' is a palindrome
s = "Consistency"
print(s == s[::-1])  # False


# 36. Slice with an out-of-range stop
s = "Python"
print(s[0:100])  # Python
# No error because Python adjusts the stop index
# to the available string length.


# 37. Extract the middle 3 characters of a 7-character string
s = "Python!"
print(s[2:5])  # tho


# 38. Extract the domain from an email address
s = "user@email.com"
print(s[s.find('@') + 1:])  # email.com


# 39. Print every 3rd character of 'abcdefghij'
s = "abcdefghij"
print(s[::3])  # adgj


# 40. Reverse only the first 5 characters of a string
s = "Programming"
print(s[:5][::-1] + s[5:])  # gorPmramming


# 41. Extract the file extension from 'report.pdf'
s = "report.pdf"
print(s[s.rfind('.') + 1:])  # pdf


# 42. Slice using a negative start and negative stop
s = "Programming"
print(s[-6:-2])  # ammi


# 43. Get the first half and second half of an even-length string
s = "PythonCode"
print(s[:len(s)//2])   # Pytho
print(s[len(s)//2:])   # nCode


# 44. Predict s[100:200] for a 5-character string
s = "Hello"
print(s[100:200])  # Empty string: ''


# 45. Reverse a string in steps of 2 using [::-2]
s = "Programming"
print(s[::-2])  # gimroP


# 46. Extract every character except the first and last
s = "Consistency"
print(s[1:-1])  # onsistenc
