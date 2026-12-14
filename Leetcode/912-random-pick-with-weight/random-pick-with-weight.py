import random
class Solution:

    def __init__(self, w: list[int]):
        self.prefix = [0] * len(w)

        running = 0
        for i in range(len(w)):
            running += w[i]
            self.prefix[i] = running
        
        self.total = self.prefix[-1]

    def pickIndex(self) -> int:
        target = random.randint(1, self.total) # this is a properly weighted chance

        # binary search on which index it belongs to
        # i.e. highest index thats <= value
        ans = -1
        lo, hi = 0, len(self.prefix) - 1

        while lo <= hi:
            mid = (lo + hi) // 2

            if target <= self.prefix[mid]:
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1

        return ans

        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()