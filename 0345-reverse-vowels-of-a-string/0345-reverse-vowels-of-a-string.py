class Solution(object):
    def reverseVowels(self, s):
        vowels = "aeiouAEIOU"

        char =list(s)

        left = 0
        right = len(char)-1

        while left< right:
            if char[left] not in vowels:
                left += 1
                continue
            if char[right] not in vowels:
                right -= 1
                continue

            char[left],char[right] = char[right],char[left]

            left += 1
            right -=1

        return "".join(char)     
      
        