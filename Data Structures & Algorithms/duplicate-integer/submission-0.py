class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts = {}
        max_counts = 0
        for num in nums:
            if num in counts.keys():
                counts[num] += 1
                max_counts = max(0, counts[num])
                if max_counts > 1: return True
            else:
                counts[num] = 1
        
        return False
        
            
        