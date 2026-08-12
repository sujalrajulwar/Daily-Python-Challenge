# You are given a string s, and your task is to reverse the string.

# Examples:

# Input: s = "Geeks"
# Output: "skeeG"
# Input: s = "for"
# Output: "rof"
# Input: s = "a"
# Output: "a"

s = "Geeks"
res = ""
for char in range(len(s) - 1, -1, -1):
    res += s[char]
print(res)
