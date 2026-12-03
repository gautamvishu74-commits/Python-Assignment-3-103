"""
Assignment 3 - Question 6
Write a program to count uppercase and lowercase characters in a string.
"""

s = input("Enter a string: ")
up = sum(1 for ch in s if ch.isupper())
lo = sum(1 for ch in s if ch.islower())
print("Uppercase =", up)
print("Lowercase =", lo)
