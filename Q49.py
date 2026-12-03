"""
Assignment 3 - Question 49
Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
"""

t = (1, 2, 3)
try:
    t[0] = 10
except TypeError as e:
    print("Error:", e)
t = t + (4,)
print("New tuple (concatenation):", t)
lst = list(t)
lst[0] = 100
t = tuple(lst)
print("Modified via list conversion:", t)
