"""
Assignment 3 - Question 12
Write a program to find the first and last occurrence of a character using string methods.
"""

s = input("Enter a string: ")
ch = input("Enter a character: ")
print("First occurrence index:", s.find(ch))
print("Last occurrence index :", s.rfind(ch))
