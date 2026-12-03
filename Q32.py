"""
Assignment 3 - Question 32
Write a program to append five elements to an existing list.
"""

lst = [1, 2, 3]
for i in range(5):
    lst.append(int(input(f"Enter element {i + 1}: ")))
print(lst)
