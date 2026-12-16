
# CONSISTENCY AI - Week-2


# 1. Write 2,500,000 using underscores
number = 2_500_000
print(number)


# 2. Convert 0b1111 to decimal
binary_number = 0b1111
print(binary_number)  # 15


# 3. Write 200 in binary, octal, and hexadecimal
number = 200
print(bin(number))  # 0b11001000
print(oct(number))  # 0o310
print(hex(number))  # 0xc8


# 4. Predict round(4.5) and round(5.5)
print(round(4.5))  # 4
print(round(5.5))  # 6


# 5. Round 3.14159 to 3 decimal places
x = 3.14159
print(round(x, 3))  # 3.142


# 6. Round 2500 to the nearest thousand
print(round(2500, -3))  # 2000


# 7. Why is 0.1 + 0.2 == 0.3 False?
print(0.1 + 0.2 == 0.3)  # False


# 8. Safe float comparison using tolerance
a = 0.1 + 0.2
b = 0.3
print(abs(a - b) < 1e-9)  # True


# 9. Use divmod(29, 4)
print(divmod(29, 4))  # (7, 1)


# 10. Find maximum and minimum without sorting
numbers = [4, 9, 1, 7]
print(max(numbers))  # 9
print(min(numbers))  # 1


# 11. Absolute difference between -8 and 5
print(abs(-8 - 5))  # 13


# 12. Sum numbers from 1 to 100
print(sum(range(1, 101)))  # 5050


# ==========================================
# TYPE CASTING
# ==========================================


# 13. Cast 9.99 to int
print(int(9.99))  # 9


# 14. Cast -9.99 to int
print(int(-9.99))  # -9


# 15. Convert string '17' to int
print(int('17'))  # 17


# 16. Why does int('17.0') raise an error?
# int() cannot directly convert a decimal string.
# print(int('17.0'))  # ValueError


# 17. Fix int('17.0')
print(int(float('17.0')))  # 17


# 18. Cast True and False to int
print(int(True))   # 1
print(int(False))  # 0


# 19. Parse '101' as binary
print(int('101', 2))  # 5


# 20. Parse 'ff' as hexadecimal
print(int('ff', 16))  # 255


# 21. Cast 7 to float and string
number = 7
print(float(number))  # 7.0
print(str(number))    # 7


# 22. Cast a list [1, 2, 3] to string
my_list = [1, 2, 3]
print(str(my_list))  # [1, 2, 3]


# 23. Predict Boolean values
print(bool(' '))   # True
print(bool(''))    # False
print(bool([0]))   # True
print(bool([]))    # False


# 24. Safely convert user input to integer
try:
    number = int(input("Enter a number: "))
    print(number)
except ValueError:
    print("Invalid input! Enter a valid integer.")


# 25. Difference between int(-7.9) and -7.9 // 1
print(int(-7.9))  # -7
print(-7.9 // 1)  # -8.0


# 26. Cast 3.999999 to int and round()
number = 3.999999
print(int(number))    # 3
print(round(number))  # 4

