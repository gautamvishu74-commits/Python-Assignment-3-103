"""
Assignment 3 - Question 13
Write a program to check whether a given string starts and ends with a particular character.
"""

s = input("Enter a string: ")
ch1 = input("Enter starting character: ")
ch2 = input("Enter ending character: ")
print("Starts with", ch1, ":", s.startswith(ch1))
print("Ends with", ch2, ":", s.endswith(ch2))
