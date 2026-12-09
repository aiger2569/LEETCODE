class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        current_sum = sum(nums[:k])
        max_sum = current_sum
        
        
        for r in range(k, len(nums)):
            current_sum += nums[r] - nums[r - k]
            if current_sum > max_sum:
                max_sum = current_sum
                
        return max_sum / k