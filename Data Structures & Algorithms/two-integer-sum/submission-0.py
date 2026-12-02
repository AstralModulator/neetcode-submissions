from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        required : defaultdict[int, None | int] = defaultdict(lambda: None)
        i = 0
        for val in nums:
            if required[val] != None:
                return [required[val], i]
            b = target - val
            required[b] = i
            i += 1
            


        