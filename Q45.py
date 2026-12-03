"""
Assignment 3 - Question 45
Write a program to demonstrate the use of append(), extend() and insert() methods.
"""

lst = [1, 2, 3]
lst.append(4)
print("append(4)       :", lst)
lst.append([5, 6])
print("append([5, 6])  :", lst)
lst = [1, 2, 3]
lst.extend([5, 6])
print("extend([5, 6])  :", lst)
lst.insert(1, 99)
print("insert(1, 99)   :", lst)
