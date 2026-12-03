# Given a string s, consisting of lowercase alphabets. Remove consecutive duplicate characters from the string. 

# Example:

# Input: s = "aabb"
# Output: "ab" 
# Explanation: The character 'a' at index 2 is the same as 'a' at index 1, so it is removed.Similarly, the character 'b' at index 4 is the same as 'b' at index 3, so it is removed. The final string is "ab".
# Input: s = "aabaa"
# Output: "aba"
# Explanation: The character 'a' at index 2 is the same as 'a' at index 1, so it is removed. The character 'a' at index 5 is the same as 'a' at index 4, so it is removed. The final string is "aba".
# Input: s = "aaaa"
# Output: "a"
# Explanation: "aaaa" => "aaa" => "aa" => "a" 
# Constraints:
# 1 ≤ n ≤ 106
# All characters in the string are lowercase English alphabets.

s = "aabaa"

class Solution:
    def removeDuplicates(self, s):
        # code here
        ans = ""
        for char in range(len(s)-1):
            if s[char] == s[char+1]:
                continue
            else:
                ans += s[char]
        ans += s[-1]
        return ans


obj = Solution()
print(obj.removeDuplicates(s))