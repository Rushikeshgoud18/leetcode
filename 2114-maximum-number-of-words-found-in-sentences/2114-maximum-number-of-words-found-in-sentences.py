class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        max_word = 0
        for i in sentences:
            word_count = len(i.split())
            if word_count > max_word:
                max_word = word_count
        return max_word