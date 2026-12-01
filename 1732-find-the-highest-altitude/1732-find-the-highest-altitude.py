class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        current = 0
        highest = 0

        for i in gain:
            current += i
            if current > highest:
                highest = current
        return highest

        