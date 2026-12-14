import heapq
class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        left, right = self.left, self.right
        heapq.heappush_max(left, num)

        if left and right and left[0] > right[0]:
            num = heapq.heappop_max(left)
            heapq.heappush(right, num)

        if abs(len(left) - len(right)) > 1:
            if len(left) - len(right) > 1:
                num = heapq.heappop_max(left)
                heapq.heappush(right, num)
            else:
                num = heapq.heappop(right)
                heapq.heappush_max(left, num)
        

    def findMedian(self) -> float:
        left, right = self.left, self.right

        if len(left) == len(right): return (left[0] + right[0]) / 2
        elif len(left) > len(right): return left[0]
        else: return right[0]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()