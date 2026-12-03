"""
Assignment 3 - Question 7
Write a program to count the number of digits, alphabets and special characters in a string.
"""

s = input("Enter a string: ")
d = a = sp = 0
for ch in s:
    if ch.isdigit():
        d += 1
    elif ch.isalpha():
        a += 1
    else:
        sp += 1
print("Digits =", d, "| Alphabets =", a, "| Special characters (incl. spaces) =", sp)
