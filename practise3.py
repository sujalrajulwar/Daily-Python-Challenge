# Given a string consisting of lowercase english alphabets. Find the repeated character present first in the string.

# NOTE - If there are no repeating characters return '#'.

# Example 1:

# Input:
# S = "geeksforgeeks"
# Output: g
# Explanation: g, e, k and s are the repeating
# characters. Out of these, g occurs first.
# Example 2:

# Input:
# S = "abcde"
# Output: -1
# Explanation: No repeating character present. (You need to return '#')


s = "geeksforgeeks"
out = {}

for char in s:
    if char in out:
        out[char] += 1
    else:
        out[char] = 1

for key, val in out.items():
    if val > 1:
        print(key)
    else:
        continue
print("#")
