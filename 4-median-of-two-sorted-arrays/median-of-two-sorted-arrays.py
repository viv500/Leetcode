# note: mid is the final number in left partition
# invariant: if A[mid] <= B[mid + 1] and B[mid] <= A[mid + 1], correct partition
# exchanging num1 and num2 is O(1)
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        total_length = len(nums1) + len(nums2)
        half_length = total_length // 2
        odd_length = total_length % 2

        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1

        lo, hi = 0, len(nums1)
        
        while True:
            i = (lo + hi) // 2
            j = half_length - i

            Aleft = nums1[i - 1] if i > 0 else float("-inf")
            Bleft = nums2[j - 1] if j > 0 else float("-inf")
            Aright = nums1[i] if i < len(nums1) else float("inf")
            Bright = nums2[j] if j < len(nums2) else float("inf")

            if Aleft <= Bright and Bleft <= Aright:
                if odd_length: return min(Aright, Bright)
                else: return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
            elif Aleft > Bright:
                hi = i - 1
            else:
                lo = i + 1





