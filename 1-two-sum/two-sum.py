class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        comp = {}
        for index, num in enumerate(nums):
            if target - num in comp: return [index, comp[target - num]]

            comp[num] = index