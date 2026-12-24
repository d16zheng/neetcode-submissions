from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = defaultdict(int)

        for i, num in enumerate(nums):
            if num in dic:
                return [(dic[num]), i]
            
            dic[target - num] = i
        
        