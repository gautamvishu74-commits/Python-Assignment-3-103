"""
Assignment 3 - Question 34
Write a program to delete an element from a specified index using pop().
"""

lst = [10, 20, 30, 40, 50]
idx = int(input("Enter index to delete: "))
if -len(lst) <= idx < len(lst):
    removed = lst.pop(idx)
    print("Removed:", removed)
    print(lst)
else:
    print("Invalid index")
