# Two Sum - Pair with Given Sum
# Solved
# Difficulty: EasyAccuracy: 30.61%Submissions: 628K+Points: 2Average Time: 20m
# Given an array arr[] of integers and another integer target. Determine if there exist two distinct indices such that the sum of their elements is equal to the target.

# Examples:

# Input: arr[] = [0, -1, 2, -3, 1], target = -2
# Output: true
# Explanation: arr[3] + arr[4] = -3 + 1 = -2
# Input: arr[] = [1, -2, 1, 0, 5], target = 0
# Output: false
# Explanation: None of the pair makes a sum of 0
# Input: arr[] = [11], target = 11
# Output: false
# Explanation: No pair is possible as only one element is present in arr[]
# Constraints:

# -2*105 ≤ target ≤ 2*105
# 1 ≤ arr.size() ≤ 105
# -105 ≤ arr[i] ≤ 105


class Solution:
    def twoSum(self, arr, target):
        # code here
        sorted_arr = sorted(arr)
        # -3, -1, 0, 1, 2

        i = 0
        j = len(sorted_arr) - 1

        while i < j:
            current_sum = sorted_arr[i] + sorted_arr[j]

            if current_sum == target:
                return True
            elif current_sum > target:
                j -= 1
            else:
                i += 1

        return False
