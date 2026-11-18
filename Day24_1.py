# Given two non-empty strings s1 and s2, consisting only of lowercase English letters, determine whether they are anagrams of each other or not.
# Two strings are considered anagrams if they contain the same characters with exactly the same frequencies, regardless of their order.

# Examples:

# Input: s1 = "geeks" s2 = "kseeg"
# Output: true 
# Explanation: Both the string have same characters with same frequency. So, they are anagrams.
# Input: s1 = "allergy", s2 = "allergyy" 
# Output: false 
# Explanation: Although the characters are mostly the same, s2 contains an extra 'y' character. Since the frequency of characters differs, the strings are not anagrams. 
# Input: s1 = "listen", s2 = "lists" 
# Output: false 
# Explanation: The characters in the two strings are not the same — some are missing or extra. So, they are not anagrams.
# Constraints:

# 1 ≤ s1.size(), s2.size() ≤ 105
# s1 consists only of lowercase English alphabets
# s2 consists only of lowercase English alphabets


class Solution:
    def areAnagrams(self, s1, s2):
       # code here
        s1_arr = [0]*26
        s2_arr = [0]*26
       
        for char in s1:
            s1_arr[ord(char)-97] += 1
        for char in s2:
            s2_arr[ord(char)-97] += 1
        
        if s1_arr == s2_arr:
            return True
        
    
        return False


obj = Solution()

s1 = "geeks"
s2 = "kseeg"

result = obj.areAnagrams(s1,s2)
print(result)  # Output: True
