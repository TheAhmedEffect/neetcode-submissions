class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i,num in enumerate(nums):
            add = target-num
            if add in seen:
                return[seen[add],i]
            seen[num]=i
        return[]