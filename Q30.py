"""
Assignment 3 - Question 30
Write a program to count the number of even and odd elements in a list.
"""

lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = sum(1 for x in lst if x % 2 == 0)
print("Even =", even, "| Odd =", len(lst) - even)
