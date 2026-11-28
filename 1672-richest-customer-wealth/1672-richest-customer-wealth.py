class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        total_wealth = 0

        for i in accounts:
            wealth = sum(i)
            if wealth > total_wealth:
                total_wealth = wealth
        return total_wealth
