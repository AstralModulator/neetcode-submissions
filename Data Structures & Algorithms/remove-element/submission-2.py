class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        length = len(nums)
        j = length - 1
        counter = 0
        while i <= j:
            if nums[j] == val:
                j -= 1
                counter += 1
                continue
            if nums[i] != val:
                i += 1
                continue
            nums[i], nums[j] = nums[j], nums[i]
            counter += 1
            j -= 1
        return (length - counter)       
            
        