"""
Assignment 3 - Question 35
Write a program to sort a list in ascending and descending order.
"""

lst = [34, 5, 78, 12, 56]
print("Ascending :", sorted(lst))
print("Descending:", sorted(lst, reverse=True))
lst.sort()
print("After lst.sort():", lst)
lst.sort(reverse=True)
print("After lst.sort(reverse=True):", lst)
