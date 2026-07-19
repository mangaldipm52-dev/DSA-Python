"""

LeetCode: 1. Two Sum

Approach:

- Hash Map

Time Complexity:

O(n)

Space Complexity:

O(n)

Date:

2026-07-16

""" 


class Solution:
    def twoSum(self, nums, target):
        hashmap = {}

        for i, num in enumerate(nums):
            diff = target - num

            if diff in hashmap:
                return [hashmap[diff], i]

            hashmap[num] = i