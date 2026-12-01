# Given an unsorted array arr[] of size n, containing elements from the range 1 to n, it is known that one number in this range is missing, and another number occurs twice in the array, find the both numbers.

# Examples:

# Input: arr[] = [2, 2]
# Output: [2, 1]
# Explanation: Repeating number is 2 and the missing number is 1.
# Input: arr[] = [1, 3, 3]
# Output: [3, 2]
# Explanation: Repeating number is 3 and the missing number is 2.
# Input: arr[] = [4, 3, 6, 2, 1, 1]
# Output: [1, 5]
# Explanation: Repeating number is 1 and the missing number is 5.
# Constraints:

# arr.size() ≤ 106
# 1 ≤ arr[i] ≤ arr.size()

arr = [4, 3, 6, 2, 1, 1]

e_dict = {}
sum = 0

for i in range(len(arr)):
    if arr[i] in e_dict:
        e_dict[arr[i]] += 1
    else:
        e_dict[arr[i]] = 1

for key, val in e_dict.items():
    if val > 1:
        repeating = key
    sum += key

# Calculate the missing number
n = len(arr)
expected_sum = n * (n + 1) // 2
missing = expected_sum - (sum - repeating)

print([repeating, missing])
