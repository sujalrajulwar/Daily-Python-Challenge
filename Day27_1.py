# Minimum Distance in Array
# Solved
# Difficulty: EasyAccuracy: 19.75%Submissions: 263K+Points: 2Average Time: 15m
# Given an array, arr[]. Find the minimum index based distance between two different elements of the array, x and y. Return -1, if either x or y does not exist in the array.

# Examples:

# Input: arr[] = [1, 2, 3, 2], x = 1, y = 2
# Output: 1
# Explanation: x = 1 and y = 2. There are two distances between x and y, which are 1 and 3 out of which the least is 1.
# Input: arr[] = [86, 39, 90, 67, 84, 66, 62], x = 42, y = 12
# Output: -1
# Explanation: x = 42 and y = 12. We return -1 as x and y don't exist in the array.
# Input: arr[] = [10, 20, 30, 40, 50], x = 10, y = 50
# Output: 4
# Explanation: The distance between x = 10 (index 0) and y = 50 (index 4) is 4, which is the only distance between them.
# Constraints:

# 1 ≤ arr.size() ≤ 105
# 0 ≤ arr[i], x, y ≤ 105
# x != y

arr = [1, 2, 3, 2]
x = 1
y = 2


class Solution:
    def minDist(self, arr: list[int], x: int, y: int) -> int:
        # code here
        x_index = -1
        y_index = -1
        ans = float("inf")

        for i in range(len(arr)):
            if arr[i] == x:
                x_index = i

            elif arr[i] == y:
                y_index = i

            else:
                continue

            if x_index != -1 and y_index != -1:
                ans = min(ans, abs(x_index - y_index))

        if ans == float("inf"):
            return -1

        else:
            return ans


obj = Solution()
print(obj.minDist(arr, x, y))
