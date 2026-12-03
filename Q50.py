"""
Assignment 3 - Question 50
Write a program to create two sets and perform union, intersection, difference and symmetric difference operations.
"""

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7}
print("Set A =", a, "| Set B =", b)
print("Union               :", a | b, a.union(b))
print("Intersection        :", a & b, a.intersection(b))
print("Difference (A - B)  :", a - b, a.difference(b))
print("Symmetric difference:", a ^ b, a.symmetric_difference(b))
