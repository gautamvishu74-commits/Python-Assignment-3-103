"""
Assignment 3 - Question 25
Write a program to check whether two strings are equal, ignoring their case.
"""

a = input("Enter first string: ")
b = input("Enter second string: ")
if a.lower() == b.lower():
    print("Strings are equal (ignoring case)")
else:
    print("Strings are not equal")
