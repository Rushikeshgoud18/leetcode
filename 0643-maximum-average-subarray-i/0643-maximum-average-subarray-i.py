class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        n = len(nums)
        window_sum = 0

        for i in range(k):
            window_sum += nums[i]
            max_sum = window_sum
        for j in range(k,n):
            window_sum -= nums[j-k]
            window_sum +=nums[j]

            max_sum = max(window_sum,max_sum)
        return max_sum / float(k) 

       