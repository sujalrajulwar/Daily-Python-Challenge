# Given a string s of lowercase alphabets. The task is to find the maximum occurring character in the string s. If more than one character occurs the maximum number of times then print the lexicographically smaller character.

# Examples:

# Input: s = "testsample"
# Output: 'e'
# Explanation: 'e' is the character which is having the highest frequency.
# Input: s = "output"
# Output: 't'
# Explanation: 't' and 'u' are the characters with the same frequency, but 't' is lexicographically smaller.
# Constraints:
# 1 ≤ |s| ≤ 100


class Solution:
    def getMaxOccuringChar(self, s):
        # code here
        freq_dict = {}

        for char in s:
            if char in freq_dict:
                freq_dict[char] += 1
            else:
                freq_dict[char] = 1

        highest_freq = 0
        max_char = ""

        for char, freq in freq_dict.items():
            if freq > highest_freq:
                highest_freq = freq
                max_char = char

            elif freq == highest_freq and char < max_char:
                max_char = char

        return max_char
