"""
Assignment 3 - Question 3
Write a program to count vowels and consonants separately in a string.
"""

s = input("Enter a string: ")
v = c = 0
for ch in s.lower():
    if ch.isalpha():
        if ch in "aeiou":
            v += 1
        else:
            c += 1
print("Vowels     =", v)
print("Consonants =", c)
