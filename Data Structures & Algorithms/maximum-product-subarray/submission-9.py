class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product = nums[0]
        min_product = nums[0]
        result = nums[0]

        for num in nums[1:]:
            candidates = (num, num * min_product, num * max_product)
            max_product, min_product = max(candidates), min(candidates)
            result = max(result, max_product)

        return result