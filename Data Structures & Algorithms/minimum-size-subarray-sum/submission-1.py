class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left, total_sum = 0, 0
        result = float('inf')

        for right in range(len(nums)):
            total_sum += nums[right]
            while total_sum >= target:
                result = min(result, right - left + 1)
                total_sum -= nums[left]
                left += 1

        return 0 if result == float('inf') else int(result)