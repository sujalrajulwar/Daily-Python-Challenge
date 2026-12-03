# Given two strings s1 and s2, merge them alternatively i.e. the first character of s1 then the first character of s2 and so on till the strings end.

# Note: Add the whole string if other string is empty.

# Examples:

# Input: s1 = "Hello", s2 = "Bye"
# Output: HBeylelo
# Explanation: The characters of both the given strings are arranged alternatlively.
# Input: s1 = "abc", s2 = "def"
# Output: adbecf
# Explanation: The characters of both the given strings are arranged alternatlively.
# Constraints:
# 1<=|s1|, |s2| <=103

s1 = "Hello"
s2 = "Bye"


class Solution:
    def merge(self, s1, s2):
        # code here
        res = ""
        i = 0
        j = 0

        while i < len(s1) and j < len(s2):
            res += s1[i]
            res += s2[j]

            i += 1
            j += 1

        if len(s2) < len(s1):
            res += s1[len(s2) :]

        else:
            res += s2[len(s1) :]

        return res


ob = Solution()
print(ob.merge(s1, s2))
