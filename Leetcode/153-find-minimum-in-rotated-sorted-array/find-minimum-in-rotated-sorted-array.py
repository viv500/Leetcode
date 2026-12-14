class Solution:
    def findMin(self, nums: list[int]) -> int:
        lo, hi = 0, len(nums) - 1

        while lo <= hi:
            mid = (lo + hi) // 2
            val = nums[mid]

            if nums[lo] <= nums[mid] and nums[mid] <= nums[hi]:
                return nums[lo]
            elif nums[lo] > nums[mid]:
                hi = mid
            else: lo = mid + 1