
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seq = sorted(nums)
        for i in range(len(seq) - 1):
            if seq[i] == seq[i+1]:
                return True
        return False
            
        