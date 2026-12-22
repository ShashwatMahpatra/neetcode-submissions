class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        longest=1
        curr=1
        nums=sorted(nums)
        for i in range(len(nums)):
            if(nums[i]==nums[i-1]+1):
                curr+=1
                longest=max(longest,curr)
            elif(nums[i]!=nums[i-1]):
                curr=1
        return longest