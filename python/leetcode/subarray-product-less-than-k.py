class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        start = 0
        end = 0
        count = 0
        product = 1
        while start <= end and end < len(nums):
            product *= nums[end]
            if product < k:
                count += 1
                if end < len(nums) - 1:
                    end += 1
                else:
                    product = nums[start]
                    start += 1
                    end = start
            else:
                product = 1
                start += 1
                end = start
        return count

