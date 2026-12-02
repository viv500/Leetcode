class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = right = 0
        running = 0
        min_size = float("inf")

        while right < len(nums):
            running += nums[right]
            while running >= target:
                min_size = min(min_size, right - left + 1)
                running -= nums[left]
                left += 1

            right += 1
            
        return min_size if min_size != float("inf") else 0