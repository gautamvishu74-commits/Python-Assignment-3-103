"""
Assignment 3 - Question 20
Write a program to demonstrate string formatting using the format() method and f-strings.
"""

name = "Amit"
marks = 88.456
print("Name: {}, Marks: {:.2f}".format(name, marks))
print("Name: {0}, Marks: {1:.1f}, Name again: {0}".format(name, marks))
print("Name: {n}, Marks: {m}".format(n=name, m=marks))
print(f"Name: {name}, Marks: {marks:.2f}")
print(f"{name:>10}|{name:<10}|{name:^10}|")
