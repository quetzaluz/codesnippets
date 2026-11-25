class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0

        start = 0
        end = 0
        count = 0
        product = 1

        while start <= end and end < len(nums):
            product *= nums[end]

            while product >= k:
                product //= nums[start]
                start += 1
            
            count += end - start + 1
            end += 1

        return count

