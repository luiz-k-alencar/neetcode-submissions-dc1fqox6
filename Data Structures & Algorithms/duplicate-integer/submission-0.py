class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = {}

        for i in range(0, len(nums)):
            if count.get(nums[i]) == 1:
                return True
            else:
                count[nums[i]] = 1

        return False