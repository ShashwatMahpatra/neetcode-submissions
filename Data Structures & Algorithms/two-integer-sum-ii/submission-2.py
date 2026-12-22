class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mp={}
        for i in range(len(numbers)):
            c=target-numbers[i]
            if c in mp:
                return [mp[c],i+1]
            mp[numbers[i]]=i+1
        return []