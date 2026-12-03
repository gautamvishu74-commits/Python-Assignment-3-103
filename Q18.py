"""
Assignment 3 - Question 18
Write a program to find the longest word in a given sentence using string operations.
"""

s = input("Enter a sentence: ")
longest = ""
for w in s.split():
    if len(w) > len(longest):
        longest = w
print("Longest word =", longest, "(length", len(longest), ")")
