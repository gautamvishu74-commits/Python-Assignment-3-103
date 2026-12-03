"""
Assignment 3 - Question 44
Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
"""

a = [1, 2, 3]
b = a          # direct assignment: same object
c = a.copy()   # copy(): new object
a.append(4)
print("a:", a)
print("b (assignment):", b, "-> changes with a")
print("c (copy)      :", c, "-> unaffected")
print("a is b:", a is b, "| a is c:", a is c)
