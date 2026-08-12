# Given two strings, s1 and s2.
# The task is to remove all characters that are common in both strings
# and then combine the remaining characters from each string to form a new string.
# The characters that are not shared between the two strings should appear in the
# result in the same order as they appear in their respective original strings.
# If, after removing the common characters, no characters are left to form the result, return "-1".

s1 = "aacdb"
s2 = "gafd"  # gfd
result = ""

for char in s1:
    if char not in s2:
        result += char
    else:
        continue
for i in s2:
    if i not in s1:
        result += i
    else:
        continue
if result == "":
    print(-1)

else:
    print(result)
