"""
Assignment 3 - Question 37
Write a program to find the second-largest element in a list.
"""

lst = [12, 45, 2, 41, 45, 31]
unique = sorted(set(lst), reverse=True)
if len(unique) >= 2:
    print("Second largest =", unique[1])
else:
    print("No second largest element")
