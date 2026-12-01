from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        dic = defaultdict(int)
        
        for num in nums:
            dic[num] += 1
            if dic[num] == 2:
                return True
        
        return False
            