"""
You are given a binary array nums, you should delete one element from it.

Return the size of the longest non-empty subarray containing only 1's in the resulting array. Return 0 if there is no such subarray.


Example 1:
Input: nums = [1,1,0,1]
Output: 3

Explanation: After deleting the number in position 2, [1,1,1] contains 3 numbers with value of 1's.

Example 2:
Input: nums = [0,1,1,1,0,1,1,0,1]
Output: 5

Explanation: After deleting the number in position 4, [0,1,1,1,1,1,0,1] longest subarray with value of 1's is [1,1,1,1,1].

Example 3:
Input: nums = [1,1,1]
Output: 2

Explanation: You must delete one element.
 

Constraints:
1 <= nums.length <= 105
nums[i] is either 0 or 1.

"""

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        if len(nums) <= 1:
            return 0

        first_num = 0
        zeros = 0
        max_length = 0
        last_num = 0

        while last_num <  len(nums):
            if nums[last_num] == 0:
                zeros += 1

            while zeros > 1:
                if nums[first_num] == 0:
                    zeros -= 1
                first_num += 1

            window_length = last_num - first_num
            max_length = max(max_length, window_length)
            last_num += 1
        
        return max_length