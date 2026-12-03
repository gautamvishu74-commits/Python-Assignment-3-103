"""
Assignment 3 - Question 31
Write a program to insert an element at a specified position in a list.
"""

lst = [10, 20, 40, 50]
pos = int(input("Enter position: "))
val = int(input("Enter value: "))
lst.insert(pos, val)
print(lst)
