"""
Assignment 3 - Question 4
Write a program to reverse a string without using built-in reverse functions.
"""

s = input("Enter a string: ")
rev = ""
for ch in s:
    rev = ch + rev
print("Reversed =", rev)
