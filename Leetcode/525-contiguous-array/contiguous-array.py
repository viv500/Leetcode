from collections import defaultdict
class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefix = defaultdict(int)
        prefix[0] = -1
        running = 0
        longest = 0

        for index, num in enumerate(nums):
            running = running + 1 if num == 1 else running - 1
            if running not in prefix:
                prefix[running] = index
            else:
                longest = max(longest, index - prefix[running])

        return longest
        