# Given a string s. Your task is to remove the vowels from the string.

# Examples:

# Input: s = "welcome to geeksforgeeks"
# Output: "wlcm t gksfrgks"
# Explanation: Vowels were ignored only consonents were returned in the same order.
# Input: s = "what is your name ?"
# Output: wht s yr nm ?


s = "welcome to geeksforgeeks"
vowels = "aeiouAEIOU"
new_s = ""

for char in s:
    if char in vowels:
        continue
    else:
        new_s += char 

print(new_s)