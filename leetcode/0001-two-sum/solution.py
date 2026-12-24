# 1. Two Sum — LeetCode (Easy)
# Topics: Array, Hash Table
# Link: https://leetcode.com/problems/two-sum/
# Accepted: 2026-12-24 · Runtime 1 ms · Memory 20.4 MB
# Language: Python3 · Synced by AlgoTide

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(0,len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]+nums[j]==target:
        #             return [i,j]             

        seen={}
        for i,num in enumerate(nums):
            complement=target-num
            if complement in seen:
                return [seen[complement],i]
            seen[num]=i
        return None
