# Given a string consisting of lowercase English alphabets, reverse only the vowels present in it and print the resulting string.

# Examples:

# Input: s = "geeksforgeeks"
# Output: "geeksforgeeks"
# Explanation: The vowels are: e, e, o, e, e. Reverse of these is also e, e, o, e, e.
# Input: s = "practice"
# Output: "prectica"
# Explanation: The vowels are a, i, e. Reverse of these is e, i, a.
# Input: s = "bcdfg"
# Output: "bcdfg"
# Explanation: There are no vowels in s.
# Constraints:
# 1<=|s|<=105

# s = "practise"


class Solution:
    def modify(self, s):
        vowels = "aeiou"
        s_list = list(s)

        i = 0
        j = len(s) - 1

        while i < j:
            if s_list[i] in vowels and s_list[j] in vowels:
                s_list[i], s_list[j] = s_list[j], s_list[i]
                i += 1
                j -= 1

            elif s_list[i] not in vowels:
                i += 1

            elif s_list[j] not in vowels:
                j -= 1

        return "".join(s_list)


obj = Solution()
print(obj.modify("practice"))
# Output: "geeksforgeeks"
